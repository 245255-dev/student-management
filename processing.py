"""Run four independent simulated jobs sequentially, threaded and with asyncio."""
import asyncio
import time
from concurrent.futures import ThreadPoolExecutor
from typing import Callable, Dict, List

from config import JOB_DELAY_SECONDS
from services import calculate_grade

# Fixed input snapshot: no job needs another job's result.
SNAPSHOT: Dict[str, object] = {"id": 999, "name": "Sample Student", "mark": 85}


def _result(job: str, output: str) -> dict:
    """Build a result dictionary for one job."""
    return {"job": job, "output": output}


# ---------- Blocking jobs (used by sequential and threaded modes) ----------

def save_record() -> dict:
    """Simulate saving a sample student record."""
    time.sleep(JOB_DELAY_SECONDS)
    return _result("save_record", f"saved student {SNAPSHOT['id']}")


def calculate_grade_job() -> dict:
    """Simulate calculating the grade of the sample student."""
    time.sleep(JOB_DELAY_SECONDS)
    return _result("calculate_grade", calculate_grade(SNAPSHOT["mark"]))


def prepare_report() -> dict:
    """Simulate preparing a report."""
    time.sleep(JOB_DELAY_SECONDS)
    return _result("prepare_report", f"report for {SNAPSHOT['name']}")


def send_notification() -> dict:
    """Simulate sending a notification."""
    time.sleep(JOB_DELAY_SECONDS)
    return _result("send_notification", f"notified {SNAPSHOT['name']}")


JOBS: List[Callable[[], dict]] = [
    save_record,
    calculate_grade_job,
    prepare_report,
    send_notification,
]


# ---------- Mode 1: sequential ----------

def run_sequential() -> List[dict]:
    """Run the jobs one after another."""
    return [job() for job in JOBS]


# ---------- Mode 2: threaded ----------

def run_threaded() -> List[dict]:
    """Run the jobs in separate threads and wait for all of them."""
    with ThreadPoolExecutor(max_workers=len(JOBS)) as pool:
        futures = [pool.submit(job) for job in JOBS]
        return [future.result() for future in futures]


# ---------- Mode 3: asyncio ----------

async def save_record_async() -> dict:
    await asyncio.sleep(JOB_DELAY_SECONDS)
    return _result("save_record", f"saved student {SNAPSHOT['id']}")


async def calculate_grade_async() -> dict:
    await asyncio.sleep(JOB_DELAY_SECONDS)
    return _result("calculate_grade", calculate_grade(SNAPSHOT["mark"]))


async def prepare_report_async() -> dict:
    await asyncio.sleep(JOB_DELAY_SECONDS)
    return _result("prepare_report", f"report for {SNAPSHOT['name']}")


async def send_notification_async() -> dict:
    await asyncio.sleep(JOB_DELAY_SECONDS)
    return _result("send_notification", f"notified {SNAPSHOT['name']}")


async def _run_all_async() -> List[dict]:
    results = await asyncio.gather(
        save_record_async(),
        calculate_grade_async(),
        prepare_report_async(),
        send_notification_async(),
    )
    return list(results)


def run_async() -> List[dict]:
    """Run the async jobs concurrently and wait for all of them."""
    return asyncio.run(_run_all_async())


# ---------- Entry point used by the route ----------

RUNNERS: Dict[str, Callable[[], List[dict]]] = {
    "sequential": run_sequential,
    "threaded": run_threaded,
    "async": run_async,
}


def process(mode: str) -> dict:
    """Run all jobs in the given mode and return results with elapsed time."""
    start = time.perf_counter()
    results = RUNNERS[mode]()
    elapsed = round(time.perf_counter() - start, 3)
    return {"mode": mode, "elapsed_seconds": elapsed, "results": results}