# -*- coding: utf-8 -*-
"""
Created on Mon May 12 17:27:34 2025

@author: ASUS
"""

"""
#### Attribute Information
0.  Age: age of the patient [years]
1.  Sex: sex of the patient [M: Male, F: Female]
2.  ChestPainType: chest pain type [TA: Typical Angina, ATA: Atypical Angina, NAP: Non-Anginal Pain, ASY: Asymptomatic]
3.  RestingBP: resting blood pressure [mm Hg]
4.  Cholesterol: serum cholesterol [mm/dl]
5.  FastingBS: fasting blood sugar [1: if FastingBS > 120 mg/dl, 0: otherwise]
6.  RestingECG: resting electrocardiogram results [Normal: Normal, ST: having ST-T wave abnormality (T wave inversions and/or ST elevation or depression of > 0.05 mV), LVH: showing probable or definite left ventricular hypertrophy by Estes' criteria]
7.  MaxHR: maximum heart rate achieved [Numeric value between 60 and 202]
8.  ExerciseAngina: exercise-induced angina [Y: Yes, N: No]
9.  Oldpeak: oldpeak = ST [Numeric value measured in depression]
10. ST_Slope: the slope of the peak exercise ST segment [Up: upsloping, Flat: flat, Down: downsloping]
11. HeartDisease: output class [1: heart disease, 0: Normal]
"""

#importar libreria pandas
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
import numpy as np

#crear el dataframe
dataframe = pd.read_csv("heart.csv", delimiter=",")
print(dataframe.head())

#distribuir entrada y salida
X = dataframe.iloc[:, :-1].values
Y = dataframe.iloc[:,  -1].values
X_codificada = X
Y_codificada = Y

#codificar las variables
labelEncoder = LabelEncoder()
X_codificada[:,1]  = labelEncoder.fit_transform(X_codificada[:,1])
X_codificada[:,2]  = labelEncoder.fit_transform(X_codificada[:,2])
X_codificada[:,8]  = labelEncoder.fit_transform(X_codificada[:,8])
X_codificada[:,10] = labelEncoder.fit_transform(X_codificada[:,10])

columnTransformer = ColumnTransformer(transformers = [("encoder", OneHotEncoder(), [6])],remainder = "passthrough")
X_codificada = columnTransformer.fit_transform(X_codificada)

# validar si hay datos faltantes
print(dataframe.isna().sum())

# completar datos
"""
Opcion 1:
dataframe = dataframe.dropna()  #metodo muy agresivo
"""


"""
Opcion 2: completar con media, mediana....

"""

imputer = SimpleImputer(missing_values = np.nan, strategy = "mean")

#implentar
imputer.fit(X_codificada[:,2:3])
X_codificada[:,2:3] = imputer.transform(X_codificada[:,2:3])
