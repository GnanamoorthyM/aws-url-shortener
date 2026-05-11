import json
import boto3
import string
import random

dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
table = dynamodb.Table('url-shortener')

def lambda_handler(event, context):
    try:
        body = event.get('body', '{}')
        if isinstance(body, str):
            body = json.loads(body)
        original_url = body.get('url')
    except:
        original_url = None

    if not original_url:
        return {
            'statusCode': 400,
            'body': json.dumps({'error': 'Missing url'})
        }

    chars = string.ascii_letters + string.digits
    short_code = ''.join(random.choices(chars, k=6))

    table.put_item(Item={
        'short_code': short_code,
        'original_url': original_url,
        'hits': 0
    })

    return {
        'statusCode': 200,
        'body': json.dumps({
            'short_code': short_code,
            'short_url': f'https://YOUR-API-ID.execute-api.us-east-1.amazonaws.com/prod/{short_code}'
        })
    }