
# # a)\
# # WITH rider_spend AS (
# #     SELECT
# #         rider,
# #         SUM(fare) AS spend
# #     FROM rides
# #     WHERE status = 'Completed'
# #     GROUP BY rider
# # )
# # SELECT
# #     rider,
# #     spend,
# #     CASE
# #         WHEN spend >= 800 THEN 'Premium'
# #         WHEN spend >= 400 THEN 'Regular'
# #         ELSE 'Low'
# #     END AS segment
# # FROM rider_spend
# # ORDER BY spend DESC;

# WITH rider_spend AS (
#     SELECT
#         rider,
#         SUM(fare) AS spend
#     FROM rides
#     WHERE status = 'Completed'
#     GROUP BY rider
# ),
# segments AS (
#     SELECT
#         rider,
#         spend,
#         CASE
#             WHEN spend >= 800 THEN 'Premium'
#             WHEN spend >= 400 THEN 'Regular'
#             ELSE 'Low'
#         END AS segment
#     FROM rider_spend
# )
# SELECT
#     segment,
#     COUNT(rider) AS number_of_riders,
#     SUM(spend) AS total_spend
# FROM segments
# GROUP BY segment;

# #d) (d) Driver cancellation percentage
# name	cancelled_rides	total_rides	cancellation_percentage
# Arjun	1	3	33.33
# Dimple	1	2	50.00

# Correction: Highest percentage first means Dimple should appear before Arjun:
# name	cancelled_rides	total_rides	cancellation_percentage
# Dimple	1	2	50.00
# Arjun	1	3	33.33