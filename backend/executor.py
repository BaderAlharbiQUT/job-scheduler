"""
executor.py

Runs jobs concurrently using threads.
Supports priority-based job ordering.
"""

import threading
import time
import random
from datetime import datetime
from errors import JobExecutionError


class Executor:
    def __init__(self, jobs, manager):
        # Store the list of jobs
        self.jobs = jobs

        # Store the TaskManager
        self.manager = manager

        # Store all threads here
        self.threads = []

    def _ts(self):
        # Return a timestamp string for logging
        return datetime.now().strftime("%H:%M:%S")

    def run_job(self, job):
        try:
            # Print start message
            print(f"[{self._ts()}] Executing job {job.job_id} ({job.description})...")

            # Simulate processing time
            time.sleep(random.randint(1, 3))

            # Randomly fail some jobs to test exception handling
            if random.random() < 0.3:
                raise JobExecutionError(job.job_id)

            # Execute the actual job
            job.execute()

            # Mark job as completed
            job.mark_done()

        except JobExecutionError as e:
            # Mark failed status on the job
            job.status = "failed"
            print(f"[{self._ts()}] Error in job {job.job_id}: {e}")

        finally:
            # Rebuild job groups inside TaskManager after status change
            self.manager.jobs_by_status.clear()
            for j in self.jobs:
                self.manager.add_job(j)

    def run(self):
        # Sort jobs by priority
        # Jobs without a priority attribute get priority 0
        sorted_jobs = sorted(
            self.jobs,
            key=lambda job: getattr(job, "priority", 0),
            reverse=True
        )

        # Create and start one thread for each job
        for job in sorted_jobs:
            t = threading.Thread(target=self.run_job, args=(job,))
            self.threads.append(t)
            t.start()

        # Wait until all threads finish
        for t in self.threads:
            t.join()