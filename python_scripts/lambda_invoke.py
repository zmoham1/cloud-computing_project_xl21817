import json
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)

def handler(event, context):
    # Log the entire event for debugging
    logger.info("New S3 Event Received:")
    logger.info(json.dumps(event))

    # Extract bucket and object details
    try:
        record = event['Records'][0]
        bucket_name = record['s3']['bucket']['name']
        object_key = record['s3']['object']['key']
        file_size = record['s3']['object'].get('size', 'Unknown')

        logger.info(f"Bucket: {bucket_name}")
        logger.info(f"Uploaded File: {object_key}")
        logger.info(f"File Size: {file_size} bytes")

    except Exception as e:
        logger.error("Error processing S3 event")
        logger.error(str(e))

    return {
        "statusCode": 200,
        "body": "S3 upload logged successfully!"
    }
