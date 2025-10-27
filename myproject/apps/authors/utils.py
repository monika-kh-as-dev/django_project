import logging

logger = logging.getLogger(__name__)

def standard_response(status, message, data=None):
    """
    Returns a wrapped standard response
    """
    return {
        "status": status,
        "message": message,
        "data": data
    }

def log_action(action, obj):
    logger.info(f"{action} - {obj}")
