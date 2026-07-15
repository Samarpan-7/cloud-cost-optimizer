import logging

from app.celery_app import celery_app

logger = logging.getLogger(__name__)


@celery_app.task
def generate_weekly_report():
    logger.info("Generating weekly cost report...")
    return "Report generated successfully"


@celery_app.task
def check_budget_alerts():
    logger.info("Checking for budget breaches...")
    return "Budget check complete"


# Import tasks AFTER celery_app exists
import app.tasks.scheduled
