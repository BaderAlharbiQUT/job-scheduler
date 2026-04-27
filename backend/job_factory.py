"""
job_factory.py

Creates job objects without the rest of the program needing to know
the exact class name.
"""

# Import all job types that the factory may create
from models import EmailJob, DataProcessingJob, PriorityJob


class JobFactory:
    @staticmethod
    def create_job(job_type, *args):
        """
        Create and return the correct job object based on job_type.

        Parameters:
            job_type (str): The type of job to create
            *args: The values needed for that job type

        Returns:
            A job object (EmailJob, DataProcessingJob, or PriorityJob)
        """

        # Create an EmailJob
        if job_type == "email":
            return EmailJob(*args)

        # Create a DataProcessingJob
        elif job_type == "data":
            return DataProcessingJob(*args)

        # Create a PriorityJob
        elif job_type == "priority":
            return PriorityJob(*args)

        # If job_type is unknown, raise an error
        else:
            raise ValueError(f"Unknown job type: {job_type}")