
import pyrebase


import firebase_admin
from firebase_admin import credentials

if not firebase_admin._apps:
    cred = credentials.Certificate("C:/Users/Administrator/Desktop/Detekcija_Teksta_RV_/Detekcija_Teksta_RV/racunalnividprojekt-firebase-admin.json")
    firebase_admin.initialize_app(cred, {
        'storageBucket': 'text-detection-app-c6172.appspot.com'
    })

config = {
    "apiKey": "AIzaSyDkNX_Eh19g3D5pxx3VSVnqlB2-_ZuFV98",
    "authDomain": "racunalnividprojekt.firebaseapp.com",
    "projectId": "racunalnividprojekt",
    "storageBucket": "racunalnividprojekt.appspot.com",
    "messagingSenderId": "249354817552",
    "appId": "1:249354817552:web:a7b9f351e5b2afeee8fa95",
    "measurementId": "G-W83FSM2QHG",
    "databaseURL": ""  # Dodajte URL ako koristite Realtime Database
}

firebase = pyrebase.initialize_app(config)
auth = firebase.auth()