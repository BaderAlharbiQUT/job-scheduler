"""
models.py

Defines the Job classes for the scheduler.
Includes encapsulation, internal job logs, and PriorityJob.
"""


class Job:
    def __init__(self, job_id, description):
        self._job_id = job_id
        self._description = description
        self._status = "pending"
        self._logs = []

    @property
    def job_id(self):
        return self._job_id

    @property
    def description(self):
        return self._description

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, new_status):
        self._status = new_status

    def add_log(self, message):
        self._logs.append(message)

    def get_logs(self):
        return self._logs

    def mark_done(self):
        self._status = "completed"
        self.add_log("Job marked as completed.")

    def execute(self):
        raise NotImplementedError("Subclasses must implement execute().")


class EmailJob(Job):
    def __init__(self, job_id, recipient):
        super().__init__(job_id, f"Send email to {recipient}")
        self._recipient = recipient

    def execute(self):
        self.add_log(f"Sending email to {self._recipient}.")
        print(f"Sending email to {self._recipient}...")
        self.mark_done()


class DataProcessingJob(Job):
    def __init__(self, job_id, dataset_name):
        super().__init__(job_id, f"Process dataset {dataset_name}")
        self._dataset_name = dataset_name

    def execute(self):
        self.add_log(f"Processing dataset {self._dataset_name}.")
        print(f"Processing dataset {self._dataset_name}...")
        self.mark_done()


class PriorityJob(Job):
    def __init__(self, job_id, description, priority):
        super().__init__(job_id, description)
        self._priority = priority

    @property
    def priority(self):
        return self._priority

    def execute(self):
        self.add_log(f"Running priority job with priority level {self._priority}.")
        print(f"Running priority job {self.job_id} with priority {self._priority}: {self.description}")
        self.mark_done()