# webhooks/views.py
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from .utils import send_telegram_alert


@csrf_exempt
@require_POST
def github_listener(request):
    try:
        # Parse the incoming JSON payload from GitHub
        payload = json.loads(request.body)

        # GitHub payloads for PRs always contain a 'pull_request' key
        if 'pull_request' in payload:
            action = payload.get('action', 'updated')  # e.g., 'opened', 'closed', 'synchronize'
            pr_data = payload.get('pull_request', {})

            pr_title = pr_data.get('title', 'Unknown PR')
            pr_url = pr_data.get('html_url', '#')
            pr_state = pr_data.get('state', 'unknown')
            author = pr_data.get('user', {}).get('login', 'Unknown User')

            # Format the Telegram alert message
            alert_text = (
                f"🚨 *Guardian Node Alert*\n\n"
                f"*Event:* PR {action.capitalize()}\n"
                f"*Author:* {author}\n"
                f"*Title:* {pr_title}\n"
                f"*State:* {pr_state.capitalize()}\n\n"
                f"[View Pull Request]({pr_url})"
            )

            # Fire the alert to your phone
            send_telegram_alert(alert_text)
            print(f"Processed GitHub PR event: {pr_title}")

        # Always return a 200 OK so GitHub knows we received it
        return JsonResponse({'status': 'success', 'message': 'GitHub Webhook received'})

    except json.JSONDecodeError:
        return JsonResponse({'status': 'error', 'message': 'Invalid JSON payload'}, status=400)
    except Exception as e:
        print(f"Server error: {e}")
        return JsonResponse({'status': 'error', 'message': 'Internal server error'}, status=500)
