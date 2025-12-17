import time
import requests

def check_website(name, url, timeout, sla_ms, retries=2):
    attempt=0
    
    while attempt<=retries:
        start=time.time()
        try:
            response=requests.get(url, timeout=timeout)
            response_time=(time.time() - start) * 1000

            status="HEALTHY"
            if response_time>sla_ms:
                status="SLOW"
            
            return {
                "name": name,
                "url": url,
                "status_code": response.status_code,
                "response_time": response_time,
                "is_up": response.status_code < 400,
                "status":status,
                "attempt": attempt+1
            }
            
        except requests.RequestException:
            attempt +=1
            time.sleep(1)
    
    return {
                "name": name,
                "url": url,
                "status_code": None,
                "response_time": None,
                "is_up": False,
                "status": "DOWN",
                "attempt": attempt + 1
            }