"""
executor.py

Runs jobs concurrently using threads.
Supports priority-based job ordering and job logs.
"""

import threading
import time
import random
from datetime import datetime
from errors import JobExecutionError


class Executor:
    def __init__(self, jobs, manager):
        # Save jobs and manager
        self.jobs = jobs
        self.manager = manager
        self.threads = []

    def _ts(self):
        # Current time for logging
        return datetime.now().strftime("%H:%M:%S")

    def run_job(self, job):
        try:
            # Add and print start log
            start_message = f"[{self._ts()}] Executing job {job.job_id} ({job.description})..."
            print(start_message)
            job.add_log(start_message)

            # Simulate processing time
            time.sleep(random.randint(1, 3))

            # Random failure test
            if random.random() < 0.3:
                raise JobExecutionError(job.job_id)

            # Run the job
            job.execute()

            # Add success log
            success_message = f"[{self._ts()}] Completed job {job.job_id}."
            print(success_message)
            job.add_log(success_message)

        except JobExecutionError as e:
            job.status = "failed"
            error_message = f"[{self._ts()}] Error in job {job.job_id}: {e}"
            print(error_message)
            job.add_log(error_message)

        finally:
            # Refresh TaskManager status groups
            self.manager.jobs_by_status.clear()
            for j in self.jobs:
                self.manager.add_job(j)

    def run(self):
        # Sort by priority if available
        sorted_jobs = sorted(
            self.jobs,
            key=lambda job: getattr(job, "priority", 0),
            reverse=True
        )

        for job in sorted_jobs:
            t = threading.Thread(target=self.run_job, args=(job,))
            self.threads.append(t)
            t.start()

        for t in self.threads:
            t.join()