"""
app.py

Build jobs, run them, and print a summary with logs.
"""

from models import EmailJob, DataProcessingJob, PriorityJob
from task_manager import TaskManager
from executor import Executor


def build_jobs():
    return [
        EmailJob(1, "user@example.com"),
        DataProcessingJob(2, "dataset_A"),
        PriorityJob(3, "Critical security alert", 10),
        PriorityJob(4, "Urgent backup task", 7),
        EmailJob(5, "admin@example.com"),
        DataProcessingJob(6, "dataset_B"),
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

    print("\n=== JOB LOGS ===")
    for job in jobs:
        print(f"\nJob {job.job_id} - {job.description} - Status: {job.status}")
        for log in job.get_logs():
            print(f"  - {log}")