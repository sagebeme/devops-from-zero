#!/usr/bin/env bash
# The jobs the schedules start.
mkdir -p /srv/duka
# shellcheck disable=SC2016  # $(id -un) is meant for the job, not for this script
for job in fetch-prices clear-photos check-stock report; do
  printf '#!/usr/bin/env bash\necho "%s ran as $(id -un)"\n' "$job" > /srv/duka/$job
done
chmod 755 /srv/duka/*
