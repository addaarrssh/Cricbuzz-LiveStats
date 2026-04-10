QUERY_LIBRARY = {
    "1. Players from India": """
        SELECT name, playingRole, battingStyle, bowlingStyle
        FROM players
        WHERE team = 'India'
        ORDER BY name;
    """,
    "2. Recent matches": """
        SELECT team1 || ' vs ' || team2 AS match_name,
               winner,
               margin,
               ground,
               matchDate
        FROM matches
        ORDER BY matchDate DESC
        LIMIT 10;
    """,
    "3. Top run scorers": """
        SELECT batsmanName,
               SUM(runs) AS total_runs,
               ROUND(AVG(runs), 2) AS average_runs,
               COUNT(*) AS innings_played
        FROM batting_summary
        GROUP BY batsmanName
        ORDER BY total_runs DESC
        LIMIT 10;
    """,
    "4. Teams with most wins": """
        SELECT winner AS team_name,
               COUNT(*) AS wins
        FROM matches
        WHERE winner <> ''
        GROUP BY winner
        ORDER BY wins DESC;
    """,
    "5. Count players by role": """
        SELECT playingRole,
               COUNT(*) AS total_players
        FROM players
        GROUP BY playingRole
        ORDER BY total_players DESC;
    """,
    "6. Highest individual scores": """
        SELECT batsmanName,
               MAX(runs) AS highest_score
        FROM batting_summary
        GROUP BY batsmanName
        ORDER BY highest_score DESC
        LIMIT 10;
    """,
    "7. Last 20 completed matches": """
        SELECT team1 || ' vs ' || team2 AS match_name,
               winner,
               margin,
               ground,
               matchDate
        FROM matches
        WHERE winner <> ''
        ORDER BY matchDate DESC
        LIMIT 20;
    """,
    "8. Players with 100+ strike rate and 100+ runs": """
        SELECT batsmanName,
               SUM(runs) AS total_runs,
               ROUND(AVG(SR), 2) AS average_strike_rate
        FROM batting_summary
        GROUP BY batsmanName
        HAVING SUM(runs) >= 100 AND AVG(SR) >= 100
        ORDER BY total_runs DESC;
    """,
    "9. Best bowlers by wickets": """
        SELECT bowlerName,
               SUM(wickets) AS total_wickets,
               ROUND(AVG(economy), 2) AS average_economy
        FROM bowling_summary
        GROUP BY bowlerName
        ORDER BY total_wickets DESC, average_economy ASC
        LIMIT 10;
    """,
    "10. Batting performance by team": """
        SELECT teamInnings AS team,
               SUM(runs) AS total_runs,
               ROUND(AVG(runs), 2) AS average_runs_per_entry
        FROM batting_summary
        GROUP BY teamInnings
        ORDER BY total_runs DESC;
    """,
    "11. Bowlers who played at least 5 matches": """
        SELECT bowlerName,
               COUNT(DISTINCT match_id) AS matches_played,
               SUM(wickets) AS total_wickets,
               ROUND(AVG(economy), 2) AS average_economy
        FROM bowling_summary
        GROUP BY bowlerName
        HAVING COUNT(DISTINCT match_id) >= 5
        ORDER BY total_wickets DESC;
    """,
    "12. Close matches": """
        SELECT team1 || ' vs ' || team2 AS match_name,
               winner,
               margin,
               ground
        FROM matches
        WHERE margin LIKE '%wickets'
           OR CAST(REPLACE(margin, ' runs', '') AS INTEGER) < 20
        ORDER BY matchDate DESC;
    """,
    "13. Fifty-plus innings": """
        SELECT batsmanName,
               COUNT(*) AS fifty_plus_scores
        FROM batting_summary
        WHERE runs >= 50
        GROUP BY batsmanName
        ORDER BY fifty_plus_scores DESC, batsmanName;
    """,
    "14. Batting boundary leaders": """
        SELECT batsmanName,
               SUM([4s]) AS total_fours,
               SUM([6s]) AS total_sixes
        FROM batting_summary
        GROUP BY batsmanName
        ORDER BY (SUM([4s]) + SUM([6s])) DESC
        LIMIT 10;
    """,
    "15. Best bowling spells": """
        SELECT bowlerName,
               match,
               wickets,
               runs,
               economy
        FROM bowling_summary
        ORDER BY wickets DESC, economy ASC
        LIMIT 10;
    """,
    "16. Team win margins": """
        SELECT winner,
               COUNT(*) AS wins,
               GROUP_CONCAT(margin, '; ') AS sample_margins
        FROM matches
        WHERE winner <> ''
        GROUP BY winner
        ORDER BY wins DESC;
    """,
    "17. Average runs by batting position": """
        SELECT battingPos,
               ROUND(AVG(runs), 2) AS average_runs,
               COUNT(*) AS innings_count
        FROM batting_summary
        GROUP BY battingPos
        ORDER BY battingPos;
    """,
    "18. Most economical bowlers": """
        SELECT bowlerName,
               COUNT(*) AS spells,
               ROUND(AVG(economy), 2) AS average_economy,
               SUM(wickets) AS total_wickets
        FROM bowling_summary
        GROUP BY bowlerName
        HAVING COUNT(*) >= 4
        ORDER BY average_economy ASC, total_wickets DESC
        LIMIT 10;
    """,
    "19. Team batting strike rates": """
        SELECT teamInnings,
               ROUND(AVG(SR), 2) AS average_strike_rate
        FROM batting_summary
        GROUP BY teamInnings
        ORDER BY average_strike_rate DESC;
    """,
    "20. Match winners by ground": """
        SELECT ground,
               winner,
               COUNT(*) AS wins_at_ground
        FROM matches
        WHERE winner <> ''
        GROUP BY ground, winner
        ORDER BY ground, wins_at_ground DESC;
    """,
    "21. All-round contributors": """
        SELECT p.name,
               p.team,
               COALESCE(bat.total_runs, 0) AS total_runs,
               COALESCE(bowl.total_wickets, 0) AS total_wickets
        FROM players p
        LEFT JOIN (
            SELECT batsmanName, SUM(runs) AS total_runs
            FROM batting_summary
            GROUP BY batsmanName
        ) bat ON p.name = bat.batsmanName
        LEFT JOIN (
            SELECT bowlerName, SUM(wickets) AS total_wickets
            FROM bowling_summary
            GROUP BY bowlerName
        ) bowl ON p.name = bowl.bowlerName
        WHERE COALESCE(bat.total_runs, 0) > 50
           OR COALESCE(bowl.total_wickets, 0) > 3
        ORDER BY total_runs DESC, total_wickets DESC
        LIMIT 15;
    """,
    "22. Player consistency snapshot": """
        SELECT batsmanName,
               ROUND(AVG(runs), 2) AS average_runs,
               ROUND(MIN(runs), 2) AS lowest_score,
               ROUND(MAX(runs), 2) AS highest_score,
               COUNT(*) AS innings_played
        FROM batting_summary
        GROUP BY batsmanName
        HAVING COUNT(*) >= 4
        ORDER BY average_runs DESC
        LIMIT 15;
    """,
    "23. Bowlers conceding least runs per spell": """
        SELECT bowlerName,
               ROUND(AVG(runs), 2) AS average_runs_conceded,
               SUM(wickets) AS total_wickets
        FROM bowling_summary
        GROUP BY bowlerName
        HAVING COUNT(*) >= 4
        ORDER BY average_runs_conceded ASC
        LIMIT 15;
    """,
    "24. Matches with biggest winning margin": """
        SELECT team1 || ' vs ' || team2 AS match_name,
               winner,
               margin,
               ground,
               matchDate
        FROM matches
        ORDER BY CAST(REPLACE(margin, ' runs', '') AS INTEGER) DESC
        LIMIT 10;
    """,
    "25. Team-wise player count": """
        SELECT team,
               COUNT(*) AS player_count
        FROM players
        GROUP BY team
        ORDER BY player_count DESC;
    """,
}
