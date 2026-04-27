"""
models.py

Defines the Job classes for the scheduler.
This version adds encapsulation and internal job logs.
"""


class Job:
    def __init__(self, job_id, description):
        # Private attributes
        self._job_id = job_id
        self._description = description
        self._status = "pending"
        self._logs = []

    # Getter for job_id
    @property
    def job_id(self):
        return self._job_id

    # Getter for description
    @property
    def description(self):
        return self._description

    # Getter for status
    @property
    def status(self):
        return self._status

    # Setter for status
    @status.setter
    def status(self, new_status):
        self._status = new_status

    # Add one log message
    def add_log(self, message):
        self._logs.append(message)

    # Return all logs
    def get_logs(self):
        return self._logs

    # Mark job as done
    def mark_done(self):
        self._status = "completed"
        self.add_log("Job marked as completed.")

    # Base execute method
    def execute(self):
        raise NotImplementedError("Subclasses must implement execute().")


class EmailJob(Job):
    def __init__(self, job_id, recipient):
        super().__init__(job_id, f"Send email to {recipient}")
        self._recipient = recipient

    def execute(self):
        self.add_log(f"Sending email to {self._recipient}.")
        print(f"Email sent to {self._recipient}")
        self.mark_done()


class DataProcessingJob(Job):
    def __init__(self, job_id, dataset_name):
        super().__init__(job_id, f"Process dataset {dataset_name}")
        self._dataset_name = dataset_name

    def execute(self):
        self.add_log(f"Processing dataset {self._dataset_name}.")
        print(f"Dataset {self._dataset_name} processed")
        self.mark_done()


class PriorityJob(Job):
    def __init__(self, job_id, description, priority):
        super().__init__(job_id, description)
        self._priority = priority

    @property
    def priority(self):
        return self._priority

    def execute(self):
        self.add_log(
            f"Running priority job with priority level {self._priority}."
        )
        print(
            f"Running priority job {self.job_id} with priority {self._priority}: {self.description}"
        )
        self.mark_done()