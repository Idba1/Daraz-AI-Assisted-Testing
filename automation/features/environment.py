"""Behave lifecycle for isolated offline browser scenarios."""

import os

from pages.live_public import PublicRunBlocked
from support.config import (
    DARAZ_BASE_URL,
    ConfigurationError,
    require_offline,
    validate_daraz_base_url,
)
from support.recording import RunRecorder, utc_now


def before_all(context):
    context.live_public = context.config.userdata.getbool("approved_public", False)
    context.recorder = RunRecorder("daraz-public" if context.live_public else "offline")
    context.public_stopped = False


def before_scenario(context, scenario):
    context.started = utc_now()
    context.blocked_reason = None
    context.evidence_ids = []
    context.observation = None
    try:
        if context.live_public:
            if "live_public" not in scenario.effective_tags or context.public_stopped:
                raise ConfigurationError("The authorized public execution has stopped or does not cover this case.")
        else:
            require_offline(scenario.effective_tags)
        validate_daraz_base_url(os.environ.get("DARAZ_BASE_URL", DARAZ_BASE_URL))
    except ConfigurationError as error:
        context.blocked_reason = str(error)
        raise


def after_step(context, step):
    if not context.live_public:
        return
    if isinstance(step.exception, PublicRunBlocked):
        context.blocked_reason = str(step.exception)
        context.public_stopped = True
    elif getattr(context, "public", None) and context.public.interrupted:
        context.blocked_reason = "The public browser encountered an access or navigation restriction."
        context.public_stopped = True


def after_scenario(context, scenario):
    context.recorder.record(
        scenario.effective_tags, context.started, scenario.status, context.blocked_reason,
        context.evidence_ids, context.observation,
    )


def after_all(context):
    context.recorder.write()
