#!/usr/bin/env python
import os
import sys
from pathlib import Path

base_dir = Path(__file__).resolve().parent
if base_dir.name == 'contrib':
    sys.path.append(str(base_dir.parent))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project.settings')

import django  # noqa: E402

django.setup()

from django.contrib.auth import get_user_model  # noqa: E402
from django.utils import timezone  # noqa: E402

from swsm.models import Schedule, UserLog  # noqa: E402

User = get_user_model()

# VERBOSE = False

# 現時刻
now_ts = timezone.now()

for user in User.objects.filter(is_active=True):
    ts = user.access_at

    # UserLog の最新レコードを取得（なければ None が返る）
    log = UserLog.objects.filter(user=user).order_by('-created_at').first()
    if log:
        ts = max(ts, log.created_at)

    # Schedule の最新レコードを取得（なければ None が返る）
    sch = Schedule.objects.filter(user=user).order_by('-updated_at').first()
    if sch:
        ts = max(ts, sch.updated_at)

    print(user.email, timezone.localtime(ts), now_ts - ts, sep='\t')
