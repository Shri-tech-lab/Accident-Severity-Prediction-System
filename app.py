from flask import Flask, render_template, request, redirect, session, Response,jsonify, flash
import mysql.connector

app = Flask(__name__)
app.config['DEBUG']
app.config['SECRET_KEY'] = 'abc'





@app.route('/home')
def home():
    return render_template('index.html')

@app.route('/')
def location():
    return render_template('loc.html')


@app.route('/save_location', methods=['POST'])
def save_location():
    data = request.json
    session['lat'] = data['lat']
    session['lon'] = data['lon']
    print(f"Location saved → Lat: {data['lat']}, Lon: {data['lon']}")

    lat =  session['lat']
    lon = session['lon']

    # Create Google Maps link
    maps_url = f"https://www.google.com/maps?q={lat},{lon}"

    print(maps_url)
    session['map'] = maps_url
    return jsonify({"status": "saved"})



@app.route('/get_location', methods=['POST'])
def get_location():
    data = request.json
    session['lat'] = data['lat']
    session['lon'] = data['lon']
    return jsonify({"status": "ok"})

@app.route("/AdminLogin")
def AdminLogin():
    return render_template('AdminLogin.html')


@app.route("/NewUser")
def NewUser():
    return render_template('Newuser.html')


@app.route("/Newuser", methods=['GET', 'POST'])
def Newuser():
    if request.method == 'POST':
        Name = request.form['name']
        Age = request.form['age']
        Gender = request.form['gender']
        Mobile = request.form['mobile']

        Email = request.form['email']

        Address = request.form['address']

        Username = request.form['username']
        Password = request.form['password']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1accidentlocapolicedb')
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO regtb VALUES ('','" + Name + "','" + Gender + "','" + Age + "' , '" + Email + "','" + Mobile + "','" + Address + "','" + Username + "','" + Password + "')")
        conn.commit()
        conn.close()
        flash(' USER REGISTER SUCCESSFULLY')

    return render_template('Userlogin.html')


@app.route("/NewHospital")
def NewHospital():
    return render_template('NewHospital.html')

@app.route("/newhospital", methods=['GET', 'POST'])
def newhospital():
    if request.method == 'POST':

        hname = request.form['hname']
        mobile = request.form['mobile']
        email = request.form['email']
        address = request.form['address']
        lat = request.form['lat']
        lon = request.form['lon']

        conn = mysql.connector.connect(
            user='root',
            password='',
            host='localhost',
            database='1accidentlocapolicedb'
        )

        cursor = conn.cursor()

        query = """
        INSERT INTO hospitaltb
        (hname, mobile, email, address, latitude, longitude)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (hname, mobile, email, address, lat, lon)

        cursor.execute(query, values)

        conn.commit()
        conn.close()

        flash('Hospital Registered Successfully')

    return render_template('NewHospital.html')

@app.route("/adminlogin", methods=['GET', 'POST'])
def adminlogin():
    if request.method == 'POST':
        if request.form['username'] == 'admin' and request.form['password'] == 'admin':

            flash("LOGIN SUCCESSFULLY")

            conn = mysql.connector.connect(user='root', password='', host='localhost', database='1accidentlocapolicedb')
            cur = conn.cursor()
            cur.execute("SELECT * FROM regtb ")
            data1 = cur.fetchall()
            return render_template('AdminHome.html', data=data1)

        else:
            flash("UserName Or Password Incorrect!")
            return render_template('AdminLogin.html')


@app.route("/UserLogin")
def UserLogin():
    return render_template('UserLogin.html')


@app.route("/Adminhome")
def Adminhomee():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1accidentlocapolicedb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM  regtb ")
    data1 = cur.fetchall()

    return render_template('Adminhome.html', data=data1)


@app.route("/HospitalInfo")
def HospitalInfo():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1accidentlocapolicedb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM  hospitaltb ")
    data1 = cur.fetchall()

    return render_template('HospitalInfo.html', data=data1)



@app.route("/newuser", methods=['GET', 'POST'])
def newuser():
    if request.method == 'POST':
        name = request.form['uname']
        mobile = request.form['mobile']
        email = request.form['email']
        address = request.form['address']
        username = request.form['username']
        password = request.form['password']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1accidentlocapolicedb')
        cursor = conn.cursor()
        cursor.execute(
            "insert into regtb values('','" + name + "','" + mobile + "','" + email + "','" + address + "','" + username + "','" + password + "')")
        conn.commit()
        conn.close()
        flash("Record Saved!")
    return render_template('UserLogin.html')


@app.route("/userlogin", methods=['GET', 'POST'])
def userlogin():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        session['uname'] = request.form['username']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1accidentlocapolicedb')
        cursor = conn.cursor()
        cursor.execute("SELECT * from regtb where username='" + username + "' and password='" + password + "'")
        data = cursor.fetchone()
        if data is None:

            flash('Username or Password is wrong')
            return render_template('Userlogin.html')
        else:

            session['mob'] = data[2]
            session['email'] = data[3]

            conn = mysql.connector.connect(user='root', password='', host='localhost', database='1accidentlocapolicedb')
            cur = conn.cursor()
            cur.execute("SELECT * FROM regtb where username='" + username + "' and Password='" + password + "'")
            data1 = cur.fetchall()
            flash("LOGIN SUCCESSFULLY")



            return render_template('Userhome.html', data=data1)


@app.route("/Userhome")
def Userhome():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1accidentlocapolicedb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb where username='" + session['uname'] + "' ")
    data1 = cur.fetchall()
    return render_template('Userhome.html', data=data1)



@app.route("/Predict")
def Predict():
    Camera1()
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1accidentlocapolicedb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb where username='" + session['uname'] + "' ")
    data1 = cur.fetchall()
    return render_template('Userhome.html', data=data1)


import math

def get_distance(lat1, lon1, lat2, lon2):
    R = 6371  # Earth radius km

    d_lat = math.radians(lat2 - lat1)
    d_lon = math.radians(lon2 - lon1)

    a = math.sin(d_lat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(d_lon/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))

    return R * c


def find_nearest_hospital(user_lat, user_lon):
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1accidentlocapolicedb')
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


import math

def get_distance1(lat1, lon1, lat2, lon2):
    R = 6371  # Earth radius km

    d_lat = math.radians(lat2 - lat1)
    d_lon = math.radians(lon2 - lon1)

    a = math.sin(d_lat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(d_lon/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))

    return R * c


def find_nearest_police(user_lat, user_lon):
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1accidentlocapolicedb')
    cursor = conn.cursor()

    cursor.execute("SELECT hname, mobile,email, latitude, longitude FROM policetb")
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




from ultralytics import YOLO
model = YOLO('runs/detect/Accident/weights/best.pt')

def Camera1():
    import cv2



    cap = cv2.VideoCapture(0)
    dd1 = 0

    # Loop through the video frames
    while cap.isOpened():
        # Read a frame from the video
        success, frame = cap.read()

        if success:
            # Run YOLO11 inference on the frame
            results = model(frame, conf=0.6)
            for result in results:
                if result.boxes:
                    box = result.boxes[0]
                    class_id = int(box.cls)
                    object_name = model.names[class_id]
                    print(object_name)

                    if object_name != '':
                        dd1 += 1

                    if dd1 == 50:
                        dd1 = 0
                        import winsound
                        filename = 'alert.wav'
                        #winsound.PlaySound(filename, winsound.SND_FILENAME)

                        annotated_frame = results[0].plot()

                        cv2.imwrite("alert.jpg", annotated_frame)

                        lat = session['lat']
                        lon = session['lon']

                        hospital = find_nearest_hospital(lat, lon)
                        police = find_nearest_police(lat, lon)
                        print(hospital)

                        if hospital:
                            hname, mobile, email, hlat, hlon = hospital
                            print(email)
                            session['email'] = email
                            print(mobile)

                            sendmail()
                            sendmsg(mobile, "Prediction Name:" + object_name)

                        if police:
                            hname, mobile, email, hlat, hlon = police
                            print(email)
                            session['email'] = email
                            print(mobile)

                            sendmail()
                            sendmsg(mobile, "Prediction Name:" + object_name)


            # Visualize the results on the frame
            annotated_frame = results[0].plot()

            # Display the annotated frame
            cv2.imshow("YOLO11 Inference", annotated_frame)

            # Break the loop if 'q' is pressed
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    # Release the video capture object and close the display window
    cap.release()
    cv2.destroyAllWindows()




def sendmsg(targetno,message):
    import requests
    requests.post(
        "http://sms.creativepoint.in/api/push.json?apikey=6555c521622c1&route=transsms&sender=FSSMSS&mobileno=" + targetno + "&text=Dear customer your msg is " + message + "  Sent By FSMSG FSSMSS")


def sendmail():
    import smtplib
    from email.mime.multipart import MIMEMultipart
    from email.mime.text import MIMEText
    from email.mime.base import MIMEBase
    from email import encoders

    fromaddr = "projectmailm@gmail.com"
    toaddr = session['email']

    msg = MIMEMultipart()
    msg['From'] = fromaddr
    msg['To'] = toaddr
    msg['Subject'] = "🚨 Accident Alert Notification"

    maps_url = session['map']

    # ✅ HTML BODY (Alert Style)
    body = f"""
    <html>
    <body style="font-family:Arial; background-color:#f4f4f4; padding:20px;">

        <div style="background:white; padding:20px; border-radius:10px; text-align:center;">

            <h2 style="color:red;">🚨 Accident Detected!</h2>

            <p style="font-size:16px;">
                Immediate assistance required at the location below:
            </p>

            <a href="{maps_url}" target="_blank"
               style="display:inline-block; padding:12px 20px; background:red; color:white;
                      text-decoration:none; border-radius:5px; font-weight:bold;">
                📍 View Location
            </a>

            <br><br>

           <p style="color:gray; font-size:14px;">
    📍 Opens in Google Maps for exact accident location
</p>

        </div>

    </body>
    </html>
    """

    msg.attach(MIMEText(body, 'html'))

    # 📸 Attach Image (optional)
    filename = "alert.jpg"
    attachment = open("alert.jpg", "rb")

    p = MIMEBase('application', 'octet-stream')
    p.set_payload(attachment.read())
    encoders.encode_base64(p)
    p.add_header('Content-Disposition', f"attachment; filename={filename}")
    msg.attach(p)

    # SMTP
    s = smtplib.SMTP('smtp.gmail.com', 587)
    s.starttls()
    s.login(fromaddr, "tdyr kebi hnyr yzyh")

    s.sendmail(fromaddr, toaddr, msg.as_string())
    s.quit()

    print("✅ Alert Mail Sent")

def sendmail1():
    import smtplib
    from email.mime.multipart import MIMEMultipart
    from email.mime.text import MIMEText
    from email.mime.base import MIMEBase
    from email import encoders

    fromaddr = "projectmailm@gmail.com"
    toaddr =  session['email']

    # instance of MIMEMultipart
    msg = MIMEMultipart()

    # storing the senders email address
    msg['From'] = fromaddr

    # storing the receivers email address
    msg['To'] = toaddr

    # storing the subject
    msg['Subject'] = "Alert"

    # string to store the body of the mail
    body = session['map']

    # attach the body with the msg instance
    msg.attach(MIMEText(body, 'plain'))

    # open the file to be sent
    filename = "alert.jpg"
    attachment = open("alert.jpg", "rb")

    # instance of MIMEBase and named as p
    p = MIMEBase('application', 'octet-stream')

    # To change the payload into encoded form
    p.set_payload((attachment).read())

    # encode into base64
    encoders.encode_base64(p)

    p.add_header('Content-Disposition', "attachment; filename= %s" % filename)

    # attach the instance 'p' to instance 'msg'
    msg.attach(p)

    # creates SMTP session
    s = smtplib.SMTP('smtp.gmail.com', 587)

    # start TLS for security
    s.starttls()

    # Authentication
    s.login(fromaddr,"tdyr kebi hnyr yzyh")

    # Converts the Multipart msg into a string
    text = msg.as_string()

    # sending the mail
    s.sendmail(fromaddr, toaddr, text)

    # terminating the session
    s.quit()

#==========================
@app.route("/NewPolice")
def NewPolice():
    return render_template('NewPolice.html')

@app.route("/newpolice", methods=['GET', 'POST'])
def newpolice():
    if request.method == 'POST':

        hname = request.form['hname']
        mobile = request.form['mobile']
        email = request.form['email']
        address = request.form['address']
        lat = request.form['lat']
        lon = request.form['lon']

        conn = mysql.connector.connect(
            user='root',
            password='',
            host='localhost',
            database='1accidentlocapolicedb'
        )

        cursor = conn.cursor()

        query = """
        INSERT INTO policetb
        (hname, mobile, email, address, latitude, longitude)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (hname, mobile, email, address, lat, lon)

        cursor.execute(query, values)

        conn.commit()
        conn.close()

        flash('Police Registered Successfully')

    return render_template('NewPolice.html')




@app.route("/PoliceInfo")
def PoliceInfo():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1accidentlocapolicedb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM  policetb ")
    data1 = cur.fetchall()

    return render_template('PoliceInfo.html', data=data1)


if __name__ == '__main__':
    app.run(debug=True, use_reloader=True)
