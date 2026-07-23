import mysql.connector

import math

def get_distance(lat1, lon1, lat2, lon2):
    R = 6371  # Earth radius km

    d_lat = math.radians(lat2 - lat1)
    d_lon = math.radians(lon2 - lon1)

    a = math.sin(d_lat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(d_lon/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))

    return R * c


def find_nearest_hospital(user_lat, user_lon):
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='26accidentlocadb')
    cursor = conn.cursor()

    cursor.execute("SELECT hname, mobile,email, latitude, longitude FROM hospitaltb")
    hospitals = cursor.fetchall()

    nearest = None
    min_dist = float('inf')

    for h in hospitals:
        hname, mobile, email, lat, lon = h
        dist = get_distance(user_lat, user_lon, float(lat), float(lon))

        if dist < min_dist:
            min_dist = dist
            nearest = (hname, mobile, email, lat, lon)

    return nearest

lat = 10.803139332886907
lon = 78.6920478186042


hospital = find_nearest_hospital(lat, lon)
print(hospital)

if hospital:
        hname, mobile,email, hlat, hlon = hospital
        print(email)