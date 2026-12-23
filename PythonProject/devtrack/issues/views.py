import json
from pathlib import Path
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Reporter, Issue, CriticalIssue, LowPriorityIssue

BASE_DIR = Path(__file__).resolve().parent.parent
REPORTERS_FILE = BASE_DIR / 'reporters.json'
ISSUES_FILE = BASE_DIR / 'issues.json'

def read_data(file_path):
    with open(file_path, 'r') as file:
        return json.load(file)

def write_data(file_path, data):
    with open(file_path, 'w') as file:
        json.dump(data, file, indent=4)

@csrf_exempt
def reporters_view(request):

    if request.method == 'GET':

        reporters = read_data(REPORTERS_FILE)

        reporter_id = request.GET.get('id')

        if reporter_id:

            reporter = next(
                (r for r in reporters if str(r['id'] )== reporter_id),
                 None
            )

            if reporter is None:
                return JsonResponse({'error': 'Reporter not found'}, status=404)

            return JsonResponse(reporter, status=200, safe=False)

        return JsonResponse(reporters, status=200, safe=False)

        
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            reporters = read_data(REPORTERS_FILE)
            reporter_id = max(
            (reporter['id'] for reporter in reporters),
            default=0,
            ) + 1
            reporter = Reporter(
                reporter_id,
                data['name'],
                data['email'],
                data['team'],
            )
            reporter.validate()
            reporters.append(reporter.to_dict())
            write_data(REPORTERS_FILE, reporters)
            return JsonResponse({
                'message': 'Reporter created successfully',
                'reporter': reporter.to_dict(),
            }, status=201)
        except (ValueError, KeyError) as error:
            return JsonResponse({'error': str(error)}, status=400)
        
        return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def issues_view(request):
    if request.method == 'GET':
        issues = read_data(ISSUES_FILE)

        issue_id = request.GET.get('id')
        status = request.GET.get('status')

        if issue_id:
            
            issue = next(
                (i for i in issues if str(i['id']) == issue_id),
                None
            )

            if issue is None:
                return JsonResponse({
                    'error': 'Issue not found'
                }, status=404)

            return JsonResponse(issue, status=200)

        if status:
            filtered_issues = [
                i for i in issues if i['status'] == status
            ]
            return JsonResponse(filtered_issues, safe=False, status=200)

        return JsonResponse(issues, safe=False, status=200)



    if request.method == 'POST':
        try:
            data = json.loads(request.body)

            issues = read_data(ISSUES_FILE)

            issue_id = max(
                (issue['id'] for issue in issues),
                default = 0
            ) + 1

            if data['priority'] == 'critical':
                issue = CriticalIssue(
                    issue_id,
                    data['title'],
                    data['description'],
                    data['status'],
                    data['priority'],
                    data['reporter_id']
            )
            elif data['priority'] == 'low':
                issue = LowPriorityIssue(
                    issue_id,
                    data['title'],
                    data['description'],
                    data['status'],
                    data['priority'],
                    data['reporter_id']
            )
            else:
                issue = Issue(
                    issue_id,
                    data['title'],
                    data['description'],
                    data['status'],
                    data['priority'],
                    data['reporter_id']
                )

            issue.validate()

            issue_dict = issue.to_dict()
            issues.append(issue_dict)
            write_data(ISSUES_FILE, issues)

            return JsonResponse({
                'message': issue.describe(),
                'issue': issue_dict
            }, status=201)


        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON format'}, status=400)
        except (ValueError, KeyError) as error:
            return JsonResponse({
                'error': str(error)
            }, status=400)
        
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)