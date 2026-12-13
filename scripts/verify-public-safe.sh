#!/bin/sh
# Copyright 2026 Phil Schuyler
# SPDX-License-Identifier: Apache-2.0
set -eu
exec python3 "$(dirname -- "$0")/verify_public_safe.py"
