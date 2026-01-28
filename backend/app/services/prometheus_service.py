import asyncio
import subprocess
import json
import os
from typing import Optional, Dict
from pathlib import Path


class PrometheusService:
    """Service for integrating with Prometheus AI engine"""

    def __init__(self, prometheus_path: str = "/home/user/prometheus-clone"):
        self.prometheus_path = Path(prometheus_path)

    async def queue_job(self, job_id: int):
        """Queue a job for processing (would use Celery in production)"""
        # For now, we'll just log it
        # In production, this would enqueue to Celery/Redis
        print(f"Job {job_id} queued for processing")

    async def process_job(
        self,
        job_type: str,
        repo_path: str,
        issue_description: str,
        env_vars: Optional[Dict] = None
    ) -> Dict:
        """
        Process a job using Prometheus

        Args:
            job_type: fix_bug, implement_feature, or answer_question
            repo_path: Path to cloned repository
            issue_description: Description of the issue/feature
            env_vars: Environment variables for testing

        Returns:
            Dict with result and status
        """

        try:
            # Prepare Prometheus command
            cmd = [
                "python",
                "-m",
                "prometheus",
                "--repo-path", repo_path,
                "--task-type", job_type,
                "--description", issue_description
            ]

            # Set environment variables
            env = os.environ.copy()
            if env_vars:
                env.update(env_vars)

            # Run Prometheus
            process = await asyncio.create_subprocess_exec(
                *cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
                env=env,
                cwd=str(self.prometheus_path)
            )

            stdout, stderr = await process.communicate()

            if process.returncode == 0:
                # Parse output
                output = stdout.decode()
                try:
                    result = json.loads(output)
                except json.JSONDecodeError:
                    result = {"output": output}

                return {
                    "status": "success",
                    "result": result
                }
            else:
                return {
                    "status": "failed",
                    "error": stderr.decode()
                }

        except Exception as e:
            return {
                "status": "failed",
                "error": str(e)
            }

    async def run_tests(self, repo_path: str, env_vars: Optional[Dict] = None) -> Dict:
        """
        Run tests in the repository

        Args:
            repo_path: Path to repository
            env_vars: Environment variables for testing

        Returns:
            Dict with test results
        """

        try:
            # Detect test framework and run tests
            # This is a simplified version - would need to detect pytest, jest, etc.

            env = os.environ.copy()
            if env_vars:
                env.update(env_vars)

            # Try pytest first
            process = await asyncio.create_subprocess_exec(
                "pytest",
                "--json-report",
                "--json-report-file=/tmp/test-results.json",
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
                env=env,
                cwd=repo_path
            )

            stdout, stderr = await process.communicate()

            # Parse test results
            try:
                with open("/tmp/test-results.json", "r") as f:
                    test_results = json.load(f)
                return {
                    "status": "success",
                    "results": test_results
                }
            except FileNotFoundError:
                return {
                    "status": "success",
                    "output": stdout.decode(),
                    "error": stderr.decode()
                }

        except Exception as e:
            return {
                "status": "failed",
                "error": str(e)
            }

    async def analyze_codebase(self, repo_path: str) -> Dict:
        """
        Analyze codebase and build knowledge graph

        Args:
            repo_path: Path to repository

        Returns:
            Dict with analysis results
        """

        try:
            cmd = [
                "python",
                "-m",
                "prometheus.parser",
                "--analyze",
                "--repo-path", repo_path
            ]

            process = await asyncio.create_subprocess_exec(
                *cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
                cwd=str(self.prometheus_path)
            )

            stdout, stderr = await process.communicate()

            if process.returncode == 0:
                output = stdout.decode()
                try:
                    result = json.loads(output)
                except json.JSONDecodeError:
                    result = {"output": output}

                return {
                    "status": "success",
                    "result": result
                }
            else:
                return {
                    "status": "failed",
                    "error": stderr.decode()
                }

        except Exception as e:
            return {
                "status": "failed",
                "error": str(e)
            }
