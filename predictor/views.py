import requests
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Team

def dashboard(request):
    # Fetch all teams. We'll pass them to the template to render the bracket.
    # In a full implementation, you'd filter these by region to populate left/right sides.
    all_teams = Team.objects.filter(is_active=True).order_by('id')
    
    context = {
        'left_teams': all_teams[:32], # Sending first 32 teams to the left side
        'right_teams': all_teams[32:] # Sending remaining 32 to the right side
    }
    return render(request, 'predictor/dashboard.html', context)

@require_POST
def sync_espn_data(request):
    url = "https://site.api.espn.com/apis/site/v2/sports/basketball/mens-college-basketball/scoreboard?groups=100"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status() 
        data = response.json()
        
        games = data.get('events', [])
        teams_updated = 0
        
        for game in games:
            try: # Isolate each game so one bad matchup doesn't break the whole loop
                competitions = game.get('competitions', [])
                if not competitions: continue
                    
                competition = competitions[0]
                competitors = competition.get('competitors', [])
                
                # Treat `None` (JSON null) explicitly as empty dicts
                predictor = competition.get('predictor') or {}
                home_team_data = predictor.get('homeTeam') or {}
                
                # Safely grab the projection, defaulting to 50 if ESPN returns null
                home_prob_raw = home_team_data.get('gameProjection')
                if home_prob_raw is None: 
                    home_prob_raw = 50.0
                    
                try:
                    home_prob = float(home_prob_raw)
                except (ValueError, TypeError):
                    home_prob = 50.0
                    
                away_prob = 100.0 - home_prob
                
                for team_data in competitors:
                    team_info = team_data.get('team', {})
                    # Fallback to displayName if shortDisplayName is missing
                    team_name = team_info.get('shortDisplayName') or team_info.get('displayName')
                    
                    if not team_name: continue
                        
                    is_home = team_data.get('homeAway') == 'home'
                    win_prob = home_prob if is_home else away_prob
                    
                    Team.objects.update_or_create(
                        name=team_name,
                        defaults={
                            'current_win_prob': win_prob / 100.0, 
                            'is_active': True 
                        }
                    )
                    teams_updated += 1
                    
            except Exception as inner_e:
                # If a game has a bizarre JSON structure, log it but keep syncing the rest
                print(f"Skipped a game due to: {inner_e}")
                continue
                
        return JsonResponse({
            'status': 'success', 
            'message': f'Successfully synced {teams_updated} tournament teams from ESPN.'
        })

    except Exception as e:
        print(f"Fatal Sync Error: {e}")
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)