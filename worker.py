"""Safe placeholder worker. Add your own authorized workload here."""
import time
while True:
    print("Placeholder worker heartbeat",flush=True)
    time.sleep(10)
