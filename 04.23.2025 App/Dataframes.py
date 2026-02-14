# -*- coding: utf-8 -*-
"""
Created on Mon May 12 19:39:22 2025

@author: ASUS
"""

# =============================================================================
# LIBRERÍAS
# =============================================================================

import pandas as pd
from sklearn.preprocessing import LabelEncoder, OneHotEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
import numpy as np

# =============================================================================
# CLASES
# =============================================================================

class Codificador:
    """
    Clase para preprocesar datos tabulares en CSV: codificación ordinal,
    imputación, eliminación de columnas y separación de variables predictoras y de salida.

    Atributos:
    ----------
    df : pd.DataFrame
        DataFrame cargado desde el archivo CSV.
    label_encoders : dict
        Diccionario que guarda los LabelEncoder usados por columna.
    imputermedia : SimpleImputer
        Objeto para imputación por media.
    imputermediama : SimpleImputer
        Objeto para imputación por mediana.
    X : pd.DataFrame
        Variables predictoras, asignadas tras aplicar 'distribuir'.
    Y : pd.Series
        Variable de salida, asignada tras aplicar 'distribuir'.
    """

    def __init__(self, df = None, delimiter = ","):
        """
        Inicializa la clase leyendo el archivo CSV y configurando objetos de imputación.

        Parámetros:
        -----------
        df : str
            Ruta del archivo CSV.
        delimiter : str, opcional
            Delimitador del archivo CSV (por defecto es ',').
        """
        if df is not None: 
            self.df = pd.read_csv(df, delimiter=delimiter)
            self.label_encoders = {}
            self.imputermedia = SimpleImputer(missing_values=np.nan, strategy="mean")
            self.imputermediama = SimpleImputer(missing_values=np.nan, strategy="median")
        

    def resumen_datos(self, df=None):
        """
        Muestra un resumen con tipo de dato, valores faltantes y categorías únicas por columna.

        Parámetros:
        -----------
        df : pd.DataFrame, opcional
            DataFrame sobre el que se quiere obtener el resumen.

        Retorna:
        --------
        pd.DataFrame:
            Tabla resumen.
        """
        if df is None:
            df = self.df

        tipos = df.dtypes.rename("Tipo de Dato")
        faltantes = df.isna().sum().rename("Faltantes")
        cualitativas = df.select_dtypes(include=['object', 'category'])
        categorias = cualitativas.nunique().rename("Categorías únicas")

        resumen = pd.concat([tipos, faltantes, categorias], axis=1)
        resumen["Categorías únicas"] = resumen["Categorías únicas"].fillna("-")

        print(resumen)
        print()
        return resumen

    def validar_columnas(self, df=None):
        """
        Imprime el número de columnas y tipo de dato por cada una.

        Parámetros:
        -----------
        df : pd.DataFrame, opcional

        Retorna:
        --------
        pd.Series
        """
        if df is None:
            df = self.df

        print(f"Número total de columnas: {df.shape[1]}")
        print("Tipos de datos por columna:")
        print(df.dtypes)
        print()
        return df.dtypes

    def caracteristicas_cualitativas(self, df=None):
        """
        Muestra cuántas características únicas tiene cada variable cualitativa.

        Parámetros:
        -----------
        df : pd.DataFrame, opcional

        Retorna:
        --------
        pd.Series
        """
        if df is None:
            df = self.df

        cualitativas = df.select_dtypes(include=['object', 'category'])
        conteo = cualitativas.nunique()

        if conteo.empty:
            print("No hay variables cualitativas en el DataFrame.")
        else:
            print(f"Número de variables cualitativas: {len(conteo)}")
            print("Características únicas por variable cualitativa:")
            print(conteo)
            print()

        return conteo

    def faltantes(self, df=None):
        """
        Muestra cantidad de datos faltantes por columna.

        Parámetros:
        -----------
        df : pd.DataFrame, opcional
        """
        if df is None:
            df = self.df

        print("Datos faltantes por columna:")
        print(df.isna().sum())

    def nominales(self, col_nominales, df=None):
        """
        Aplica codificación OneHot a columnas nominales.

        Parámetros:
        -----------
        col_nominales : list
        df : pd.DataFrame, opcional

        Retorna:
        --------
        pd.DataFrame (si se usa df externo)
        """
        if df is None:
            df = self.df
            internal = True
        else:
            df = df.copy()
            internal = False

        df_passthrough = df.drop(columns=col_nominales)

        ohe = OneHotEncoder(sparse_output=False, handle_unknown="ignore")
        ohe_array = ohe.fit_transform(df[col_nominales])
        ohe_columns = ohe.get_feature_names_out(col_nominales)
        df_ohe = pd.DataFrame(ohe_array, columns=ohe_columns, index=df.index)

        df_transformado = pd.concat([df_ohe, df_passthrough], axis=1)

        if internal:
            self.df = df_transformado
        else:
            return df_transformado

    def ordinales(self, col_ordinales, df=None):
        """
        Aplica codificación ordinal usando LabelEncoder.

        Parámetros:
        -----------
        col_ordinales : list
        df : pd.DataFrame, opcional

        Retorna:
        --------
        pd.DataFrame (si df es externo)
        """
        if df is not None:
            df = df.copy()
            for col in col_ordinales:
                le = LabelEncoder()
                df[col] = le.fit_transform(df[col].astype(str))
                self.label_encoders[col] = le
            return df
        else:
            for col in col_ordinales:
                le = LabelEncoder()
                self.df[col] = le.fit_transform(self.df[col].astype(str))
                self.label_encoders[col] = le

    def distribuir(self, col_salida, df=None):
        """
        Separa variables predictoras y de salida.

        Parámetros:
        -----------
        col_salida : str o list
        df : pd.DataFrame, opcional

        Retorna:
        --------
        tuple: (X, Y) si se usa df externo
        """
        if df is not None:
            X = df.drop(columns=col_salida)
            Y = df[col_salida]
            X = X.values
            Y = Y.values
            return X, Y
        else:
            self.X = self.df.drop(columns=col_salida)
            self.Y = self.df[col_salida]
            self.X = self.X.values
            self.Y = self.Y.values

    def imputar(self, col_imputadas, df=None, estrategia="media"):
        """
        Imputa valores faltantes usando media o mediana.

        Parámetros:
        -----------
        col_imputadas : list
        df : pd.DataFrame, opcional
        estrategia : str ("media" o "mediana")

        Retorna:
        --------
        pd.DataFrame (si df es externo)
        """
        estrategia_obj = self.imputermedia if estrategia == "media" else self.imputermediama

        if df is not None:
            df = df.copy()
            for col in col_imputadas:
                df[col] = estrategia_obj.fit_transform(df[[col]])
            return df
        else:
            for col in col_imputadas:
                self.df[col] = estrategia_obj.fit_transform(self.df[[col]])

    def eliminar(self, col_eliminar, df=None):
        """
        Elimina columnas del DataFrame.

        Parámetros:
        -----------
        col_eliminar : list
        df : pd.DataFrame, opcional

        Retorna:
        --------
        pd.DataFrame (si df es externo)
        """
        if df is not None:
            df = df.copy()
            return df.drop(columns=col_eliminar)
        else:
            self.df = self.df.drop(columns=col_eliminar)

    def preprocesar(self, df=None, col_ordinales=None, col_nominales=None, col_eliminar=None, col_imputadas=None, col_salida=None):
        """
        Aplica múltiples pasos de preprocesamiento en orden.

        Parámetros:
        -----------
        df : pd.DataFrame, opcional
        col_ordinales, col_nominales, col_eliminar, col_imputadas, col_salida : list

        Retorna:
        --------
        tuple: (X, Y) si se usa df externo
        """
        if df is not None:
            if col_ordinales: df = self.ordinales(col_ordinales, df=df)
            if col_nominales: df = self.nominales(col_nominales, df=df)
            if col_eliminar:  df = self.eliminar(col_eliminar, df=df)
            if col_imputadas: df = self.imputar(col_imputadas, df=df)
            if col_salida:    return self.distribuir(col_salida, df=df)
            return df
        else:
            if col_ordinales: self.ordinales(col_ordinales)
            if col_nominales: self.nominales(col_nominales)
            if col_eliminar:  self.eliminar(col_eliminar)
            if col_imputadas: self.imputar(col_imputadas)
            if col_salida:    self.distribuir(col_salida)

    def distribuir_entrenamiento(self, X=None, Y=None, test_size=0.2, random_state=20):
        """
        Divide datos en entrenamiento y prueba.

        Parámetros:
        -----------
        X, Y : pd.DataFrame/pd.Series, opcional
        test_size : float
        random_state : int

        Retorna:
        --------
        tuple: (X_train, X_test, Y_train, Y_test) si se usa entrada externa
        """
        if X is None and Y is None:
            self.X_train, self.X_test, self.Y_train, self.Y_test = train_test_split(
                self.X, self.Y, test_size=test_size, random_state=random_state)
        elif X is not None and Y is not None:
            return train_test_split(X, Y, test_size=test_size, random_state=random_state)
        else:
            print("Debe especificar ambos: X y Y si se usa entrada externa")

    def escalado(self, X_train=None, X_test=None):
        """
        Escala características usando StandardScaler.

        Parámetros:
        -----------
        X_train, X_test : pd.DataFrame, opcional

        Retorna:
        --------
        tuple o pd.DataFrame según los argumentos
        """
        self.sc = StandardScaler()
        
        if X_train is None and X_test is None:
            self.X_train = self.sc.fit_transform(self.X_train)
            self.X_test = self.sc.transform(self.X_test)
        elif X_train is not None and X_test is not None:
            X_train = self.sc.fit_transform(X_train)
            X_test = self.sc.transform(X_test)
            return X_train, X_test
        elif X_train is not None:
            return self.sc.fit_transform(X_train)
        elif X_test is not None:
            return self.sc.fit_transform(X_test)

# =============================================================================
# MAIN
# =============================================================================
"""
# Crear objeto con el dataset
df1 = Codificador("Titanic-Dataset.csv")
df2 = Codificador("Breast_Cancer.csv")
df3 = Codificador("heart.csv")

dataframes = [df1, df2, df3]

# Mostrar resumen inicial
#df2.resumen_datos()

# Aplicar preprocesamiento completo
df1.preprocesar(
    col_ordinales=['Embarked', 'Sex'],
    col_eliminar=['Cabin', 'Name', 'Ticket'],
    col_imputadas=['Age'],
    col_salida=['Survived']
)
df2.preprocesar(
    col_ordinales=['Race', 'Marital Status', 'T Stage ', 'N Stage', '6th Stage', 'differentiate', 'Grade', 'A Stage', 'Estrogen Status', 'Progesterone Status', 'Status'],
    col_salida=['Status']
)
df3.preprocesar(
    col_ordinales=['Sex', 'ChestPainType', 'ExerciseAngina', 'ST_Slope'],
    col_salida=['HeartDisease'],
    col_nominales=['RestingECG']
)


#df1.validar_columnas()
#df1.caracteristicas_cualitativas()
#df1.faltantes()
for df in dataframes:
    
    # Validar resultados
    df.resumen_datos()

    # Dividir en entrenamiento y prueba
    df.distribuir_entrenamiento()

    # Escalar variables
    df.escalado()
"""