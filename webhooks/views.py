import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from .utils import send_telegram_alert

@csrf_exempt
@require_POST
def gitlab_listener(request):
    try:
        # Parse the incoming JSON payload from GitLab
        payload = json.loads(request.body)

        # Check if the event is related to a Merge Request
        if payload.get('object_kind') == 'merge_request':
            mr_attrs = payload.get('object_attributes', {})

            mr_title = mr_attrs.get('title', 'Unknown MR')
            mr_url = mr_attrs.get('url', '#')
            mr_state = mr_attrs.get('state', 'unknown')
            action = mr_attrs.get('action', 'updated')
            author = payload.get('user', {}).get('name', 'Unknown User')

            # Format the alert message
            alert_text = (
                f"🚨 *Simba Node Alert*\n\n"
                f"*Event:* MR {action.capitalize()}\n"
                f"*Author:* {author}\n"
                f"*Title:* {mr_title}\n"
                f"*State:* {mr_state.capitalize()}\n\n"
                f"[View Merge Request]({mr_url})"
            )

            # Fire the alert
            send_telegram_alert(alert_text)
            print(f"Processed MR event: {mr_title}")

        return JsonResponse({'status': 'success', 'message': 'Webhook received and processed'})

    except json.JSONDecodeError:
        return JsonResponse({'status': 'error', 'message': 'Invalid JSON payload'}, status=400)
    except Exception as e:
        print(f"Server error: {e}")
        return JsonResponse({'status': 'error', 'message': 'Internal server error'}, status=500)