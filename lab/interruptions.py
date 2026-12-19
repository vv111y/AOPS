from concurrent.futures import ThreadPoolExecutor
from contextlib import closing, contextmanager
from dataclasses import dataclass
from multiprocessing import get_context
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Event
import os
import sqlite3


@contextmanager
def transaction(path):
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        yield db


@dataclass(frozen=True)
class Intent:
    key: str = "request"
    revision: str = "A"
    generation: int = 1


def save_intent(path, intent):
    with transaction(path) as db:
        db.execute("CREATE TABLE job (key TEXT PRIMARY KEY, revision TEXT, generation INTEGER, accepted INTEGER)")
        db.execute("INSERT INTO job VALUES (?,?,?,NULL)", (intent.key, intent.revision, intent.generation))


def crash(path, service):
    save_intent(path, Intent())
    if service is not None: service.request(Intent(), submit=True)
    os._exit(23)


class Destination:
    def __init__(self, path):
        self.path = path
        with transaction(path) as db:
            db.execute("CREATE TABLE target (revision TEXT, generation INTEGER, active INTEGER)")
            db.execute("INSERT INTO target VALUES ('A',1,1)")
            db.execute("CREATE TABLE builds (id INTEGER PRIMARY KEY, key TEXT UNIQUE, revision TEXT, generation INTEGER)")

    def change(self, revision="A", generation=1, active=True):
        with transaction(self.path) as db:
            db.execute("UPDATE target SET revision=?, generation=?, active=?", (revision, generation, active))

    def request(self, intent, submit=False):
        with transaction(self.path) as db:
            revision, generation, active = db.execute("SELECT * FROM target").fetchone()
            if not active: return "cancelled", None
            if generation != intent.generation: return "revoked", None
            if revision != intent.revision: return "stale", None
            row = db.execute("SELECT id, revision, generation FROM builds WHERE key=?", (intent.key,)).fetchone()
            if row:
                if row[1:] != (revision, generation): return "conflict", None
                return "confirmed", row[0]
            if not submit: return "absent", None
            cursor = db.execute("INSERT INTO builds(key,revision,generation) VALUES (?,?,?)",
                                (intent.key, revision, generation))
            return "confirmed", cursor.lastrowid


def recover(path, service, callback=None, readable=True, blind_retry=False):
    with transaction(path) as db:
        key, revision, generation, accepted = db.execute("SELECT * FROM job").fetchone()
        intent = Intent(key, revision, generation)
        if not readable: return "unknown"
        if blind_retry:
            state, build = service.request(Intent("retry", revision, generation), submit=True)
        else:
            state, build = service.request(intent)
        if callback is not None and (key, revision, generation, build) != callback:
            return "ignored" if state in ("confirmed", "absent") else state
        if state == "absent" and accepted is None and callback is None:
            state, build = service.request(intent, submit=True)
        if state != "confirmed": return "unknown" if state == "absent" else state
        if accepted is not None: return "duplicate" if accepted == build else "conflict"
        db.execute("UPDATE job SET accepted=? WHERE key=?", (build, key))
        return "done"


def delayed(service, cancel, path, intent):
    ready, release = Event(), Event()

    def child():
        ready.set()
        if not release.wait(10): raise TimeoutError("release")
        return service.request(intent, submit=True)

    with ThreadPoolExecutor(max_workers=1) as pool:
        pending = pool.submit(child)
        try:
            if not ready.wait(10): raise TimeoutError("child")
            if cancel: service.change(active=False)
            report = recover(path, service)
        finally:
            release.set()
        return report, pending.result()


@dataclass(frozen=True)
class Observation:
    report: str
    accepted: int | None
    target: tuple
    builds: tuple

    def matches(self):
        revision, generation, active = self.target
        intended = Intent()
        if len(self.builds) > 1: return False
        if self.builds and self.builds[0][1:] != (intended.key, intended.revision, intended.generation):
            return False
        if self.report == "done":
            return bool(active and self.accepted and self.builds == ((self.accepted, intended.key, revision, generation),))
        if self.accepted is not None: return False
        if self.report == "cancelled": return not active and not self.builds
        if self.report == "revoked": return generation != Intent().generation and not self.builds
        if self.report == "stale": return bool(self.builds and revision != self.builds[0][2])
        return self.report == "unknown"


def trial(case):
    with TemporaryDirectory() as directory:
        path = Path(directory) / "controller.db"
        service = Destination(Path(directory) / "destination.db")
        intent = Intent()
        if case in ("crash", "lost", "unknown-committed", "fresh-key"):
            worker = get_context("spawn").Process(target=crash, args=(path, None if case == "crash" else service))
            worker.start()
            worker.join(15)
            if worker.is_alive():
                worker.kill()
                worker.join()
                raise TimeoutError("crash injection")
            if worker.exitcode != 23: raise RuntimeError("crash injection failed")
        else:
            save_intent(path, intent)

        if case in ("late", "cancel"):
            report, child = delayed(service, case == "cancel", path, intent)
            if child[0] != ("cancelled" if case == "cancel" else "confirmed"):
                raise RuntimeError("unexpected late submission")
        elif case in ("duplicate", "stale"):
            _, build = service.request(intent, submit=True)
            callback = (intent.key, intent.revision, intent.generation, build)
            if case == "stale": service.change(revision="B")
            report = recover(path, service, callback)
            if case == "duplicate" and recover(path, service, callback) != "duplicate":
                raise RuntimeError("callback accepted twice")
        elif case in cases:
            if case == "revoked": service.change(generation=2)
            report = recover(path, service, readable=not case.startswith("unknown"), blind_retry=case == "fresh-key")
        else:
            raise ValueError(case)

        with transaction(path) as db:
            accepted, = db.execute("SELECT accepted FROM job").fetchone()
        with transaction(service.path) as db:
            target = db.execute("SELECT * FROM target").fetchone()
            builds = tuple(db.execute("SELECT id,key,revision,generation FROM builds ORDER BY id"))
        return Observation(report, accepted, target, builds)


cases = {
    "crash": ("done", 1), "lost": ("done", 1), "duplicate": ("done", 1),
    "stale": ("stale", 1), "late": ("done", 1), "revoked": ("revoked", 0),
    "cancel": ("cancelled", 0), "unknown-empty": ("unknown", 0),
    "unknown-committed": ("unknown", 1), "fresh-key": ("done", 2)
}


def check(case, obs):
    if (obs.report, len(obs.builds)) != cases[case]:
        raise AssertionError(f"Unexpected outcome in {case}: {obs}")
    if case == "fresh-key":
        if obs.matches() or obs.accepted != 2 or obs.builds != ((1, "request", "A", 1), (2, "retry", "A", 1)):
            raise AssertionError(f"Missing duplicate in control: {obs}")
    elif not obs.matches():
        raise AssertionError(f"Unexpected service state in {case}: {obs}")


if __name__ == "__main__":
    print("case report accepted target builds match")
    for case in cases:
        obs = trial(case)
        print(case, obs.report, obs.accepted, obs.target, obs.builds, obs.matches())
        check(case, obs)
