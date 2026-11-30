"""Behave lifecycle for isolated offline browser scenarios."""

import os

from support.config import (
    DARAZ_BASE_URL,
    ConfigurationError,
    require_offline,
    validate_daraz_base_url,
)
from support.recording import RunRecorder, utc_now


def before_all(context):
    context.recorder = RunRecorder()


def before_scenario(context, scenario):
    context.started = utc_now()
    context.blocked_reason = None
    try:
        require_offline(scenario.effective_tags)
        validate_daraz_base_url(os.environ.get("DARAZ_BASE_URL", DARAZ_BASE_URL))
    except ConfigurationError as error:
        context.blocked_reason = str(error)
        raise


def after_scenario(context, scenario):
    context.recorder.record(
        scenario.effective_tags, context.started, scenario.status, context.blocked_reason
    )


def after_all(context):
    context.recorder.write()
