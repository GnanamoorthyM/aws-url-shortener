import json
import boto3

dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
table = dynamodb.Table('url-shortener')

def lambda_handler(event, context):
    try:
        short_code = event['pathParameters']['short_code']
    except:
        return {
            'statusCode': 400,
            'body': json.dumps({'error': 'Missing short code'})
        }

    response = table.get_item(Key={'short_code': short_code})
    item = response.get('Item')

    if not item:
        return {
            'statusCode': 404,
            'body': json.dumps({'error': 'URL not found'})
        }

    table.update_item(
        Key={'short_code': short_code},
        UpdateExpression='SET hits = hits + :inc',
        ExpressionAttributeValues={':inc': 1}
    )

    return {
        'statusCode': 301,
        'headers': {
            'Location': item['original_url']
        },
        'body': ''
    }