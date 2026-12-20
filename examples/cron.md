# Running on a schedule

```
*/30 * * * * cd /opt/docker-hub-api && .venv/bin/python docker_hub_api.py >> logs/run.log 2>&1
```
