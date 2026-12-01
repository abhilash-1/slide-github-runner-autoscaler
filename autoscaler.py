
import os
import time
from dotenv import load_dotenv

from github_api import GitHubAPI


def main():

    load_dotenv()

    github = GitHubAPI()

    poll_interval = int(
        os.getenv("POLL_INTERVAL", "30")
    )

    print("===================================")
    print(" GitHub Runner Autoscaler")
    print("===================================")

    print(f"Repository: {github.owner}/{github.repo}")
    print(f"Polling interval: {poll_interval} seconds")

    while True:

        try:

            print("\nChecking GitHub workflow activity...")

            queued_jobs = github.get_queued_jobs()

            runners = github.get_registered_runners()

            print(f"\nRegistered runners: {len(runners)}")

            for runner in runners:
                print(
                    f"- {runner['name']} | "
                    f"Status: {runner['status']} | "
                    f"Busy: {runner['busy']}"
                )

            print(f"\nQueued jobs: {len(queued_jobs)}")

            if queued_jobs:

                for job in queued_jobs:
                    print(
                        f"- Job: {job['job_name']} | "
                        f"Workflow: {job['workflow_name']} | "
                        f"Labels: {job['labels']}"
                    )

            else:
                print("No queued jobs currently.")

            print("\nAutoscaler monitoring cycle completed.")

        except Exception as error:

            print(f"\nError communicating with GitHub: {error}")

        time.sleep(poll_interval)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nAutoscaler stopped by user.")