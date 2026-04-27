"""
app.py

Build jobs using JobFactory, run them, and print a summary with logs and timing.
"""

from job_factory import JobFactory
from task_manager import TaskManager
from executor import Executor


def build_jobs():
    return [
        JobFactory.create_job("email", 1, "user@example.com"),
        JobFactory.create_job("data", 2, "dataset_A"),
        JobFactory.create_job("priority", 3, "Critical security alert", 10),
        JobFactory.create_job("priority", 4, "Urgent backup task", 7),
        JobFactory.create_job("email", 5, "admin@example.com"),
        JobFactory.create_job("data", 6, "dataset_B"),
    ]


if __name__ == "__main__":
    jobs = build_jobs()
    manager = TaskManager()

    for job in jobs:
        manager.add_job(job)

    Executor(jobs, manager).run()

    print("\n=== SUMMARY ===")
    print(f"Pending: {len(manager.get_jobs_by_status('pending'))}")
    print(f"Completed: {len(manager.get_jobs_by_status('completed'))}")
    print(f"Failed: {len(manager.get_jobs_by_status('failed'))}")

    print("\n=== JOB LOGS & TIMING ===")
    for job in jobs:
        print(f"\nJob {job.job_id} - {job.description} - Status: {job.status}")
        print(f"Start Time: {job.start_time}")
        print(f"End Time: {job.end_time}")
        print(f"Duration: {job.duration:.2f} seconds" if job.duration is not None else "Duration: N/A")

        for log in job.get_logs():
            print(f"  - {log}")