'''Utility functions to generate chart data.'''
import colorsys

COLORS = [
    'rgb(255, 0, 41)',
    'rgb(55, 126, 184)',
    'rgb(102, 166, 30)',
    'rgb(152, 78, 163)',
    'rgb(0, 210, 213)',
    'rgb(255, 127, 0)',
    'rgb(175, 141, 0)',
    'rgb(127, 128, 205)',
    'rgb(179, 233, 0)',
    'rgb(196, 46, 96)',
]

def gen_user_color(uid):
    '''Generate deterministic color for each user based on user id'''
    x = (uid % 360) / 360.0
    r = colorsys.hsv_to_rgb(x, 1.0, 1.0)
    return 'rgb(%d, %d, %d)' % (r[0]*255, r[1]*255, r[2]*255)

def get_csum_chart(aoc):
    '''Generate data structure for cumulative score (leaderboard) chart.'''
    stars = aoc.get_all_points()
    user_pts = {}
    chart = []

    # build data
    for n,uid in enumerate(aoc.users):
        ustars = filter(lambda x: x.uid== uid, stars)
        udata = []
        uinfo = []
        pts = 0

        # cumulative sum
        for star in sorted(ustars):
            pts += stars[star]
            udata.append({'x': star.time, 'y': pts})
            uinfo.append({'day': star.day, 'idx': star.idx})

        if pts == 0:
            continue

        chart.append({
            'label': aoc.users[uid],
            'backgroundColor': gen_user_color(uid),
            'data': udata,
            'uinfo': uinfo
        })

    return chart

def get_whisker_chart(aoc):
    '''Generate data structure for box-and-whisker plot of solve times.'''
    days = sorted(aoc.days)
    chart = {
        'days': days,
        'star1': [],
        'star2': []
    }

    for d in days:
        for idx in [1,2]:
            stars = aoc.get_stars(days=[d], idxs=[idx])
            deltas = [aoc.star_elapsed(s) for s in stars]
            chart['star%d' % idx].append(
                    [s.total_seconds()/60.0 for s in deltas])

    return chart
