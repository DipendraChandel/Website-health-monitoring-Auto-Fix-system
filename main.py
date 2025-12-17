import yaml
from pipelines.health_check import check_website
from pipelines.db_pipeline import insert_health_data
from pipelines.logger import logger

with open("config/websites.yaml") as file:
    config=yaml.safe_load(file)

for site in config["websites"]:
    result=check_website(
        site["name"],
        site["url"],
        site["timeout"],
        site["sla_ms"]
    )
    
    insert_health_data(result)
    
    if result["status"]=="HEALTHY":
        logger.info(
            f"{site['name']} HEALTHY"
            f"({result['response_time']:.2f} ms)"
            f"after {result['attempt']} attempt(s)"
            )
        
    elif result["status"]=="SLOW":
        logger.warning(
            f"{site['name']} SLOW"
            f"({result['response_time']:.2f} ms)"
            f"after {result['attempt']} attempt(s)"
            )
        
    else:
        logger.error(f"{site['name']} DOWN after {result['attempt']} attempts(s)")
    
        
    print(f"Checked {site['name']} - UP: {result['is_up']}")