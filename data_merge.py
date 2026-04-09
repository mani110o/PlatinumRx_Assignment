import pandas as pd

ticket = pd.DataFrame({
    'ticket_id': ['t1', 't2'],
    'created_at': ['2021-08-19 16:45', '2021-08-21 11:09'],
    'closed_at': ['2021-08-22 12:30', '2021-08-21 17:10'],
    'outlet_id': ['o1', 'o2'],
    'cms_id': ['c1', 'c2']
})

feedbacks = pd.DataFrame({
    'cms_id': ['c1', 'c2'],
    'feedback_at': ['2021-08-21 13:20', '2021-08-22 10:00'],
    'feedback_rating': [3, 4]
})

result = pd.merge(feedbacks, ticket[['cms_id', 'created_at']], on='cms_id', how='left')

print(result)