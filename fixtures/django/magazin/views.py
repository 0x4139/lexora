import anthropic
import boto3
from django.http import JsonResponse

client = anthropic.Anthropic()


def product_assistant(request):
    msg = client.messages.create(model="claude-sonnet-4-5", max_tokens=512,
                                 messages=[{"role": "user", "content": request.POST["question"]}])
    return JsonResponse({"answer": msg.content[0].text})


def invoice_link(request, number):
    url = boto3.client("s3").generate_presigned_url(
        "get_object", Params={"Bucket": "facturi", "Key": f"{number}.pdf"}, ExpiresIn=600)
    return JsonResponse({"url": url})
