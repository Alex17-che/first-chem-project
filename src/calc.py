from matplotlib import pyplot as plt
import pandas as pd
import numpy as np

def factor(row):
    factor = (row['volume_titr'] * row['conc_titr']) / (row['volume_analyt'] * row['conc_analyt'])
    return factor

def calc_ph_strong_acid(row):
    if row['factor'] == 0:
        ph = -np.log10(row['conc_analyt'])
        return ph
    if 0 < round(row['factor'], 2) < 1:
        ph = - np.log10(row['conc_analyt']) - np.log10(1 - row['factor']) - np.log10( row['volume_analyt'] / (row['volume_analyt']  + row['volume_titr']))
        return ph
    if round(row['factor'], 2) == 1:
        ph = 7
        return ph
    if round(row['factor'], 2) > 1:
        ph = 14 + np.log10(row['conc_analyt']) + np.log10(row['factor'] - 1) + np.log10(row['volume_analyt'] / (row['volume_analyt']  + row['volume_titr']))
        return ph
    
def calc_ph_str_base(row):
    if row['factor'] == 0:
        ph = 14 + np.log10(row['conc_analyt'])
        return ph
    if 0 < round(row['factor'], 2) < 1:
        ph = 14 + np.log10(row['conc_analyt']) + np.log10(1 - row['factor']) + np.log10( row['volume_analyt'] / (row['volume_analyt']  + row['volume_titr']))
        return ph
    if round(row['factor'], 2) == 1:
        ph = 7
        return ph
    if round(row['factor'], 2) > 1:
        ph = - np.log10(row['conc_analyt']) - np.log10(row['factor'] - 1) - np.log10( row['volume_analyt'] / (row['volume_analyt']  + row['volume_titr']))
        return ph
    
def ph_for_low_str_acid(row, ka):
    if row['factor'] == 0:
        ph = - 0.5 * np.log10(row['conc_analyt'] * ka)
        return ph
    if 0 < round(row['factor'], 2) < 1:
        ph = - np.log10(ka) + np.log10(row['factor'] / (1 - row['factor']))
        return ph
    if round(row['factor'], 2) == 1:
        ph = 14 + 0.5 * np.log10((10**(-14)/ka) * row['conc_analyt'])
        return ph
    if round(row['factor'], 2) > 1:
        ph = 14 + np.log10(row['conc_analyt']) + np.log10(row['factor'] - 1) + np.log10(row['volume_analyt'] / (row['volume_analyt'] + row['volume_titr']))
        return ph
def ph_for_low_base(row, kb):
    if row['factor'] == 0:
        ph = 14 + 0.5 * np.log10(row['conc_analyt'] * kb)
        return ph
    if 0 < round(row['factor'], 2) < 1:
        ph = 14 + np.log10(kb) - np.log10(row['factor'] / (1 - row['factor'] ))
        return ph
    if round(row['factor'], 2) == 1:
        ph = - 0.5 * np.log10((10**-14/kb) * row['conc_analyt'])
        return ph
    if round(row['factor'], 2) > 1:
        ph = -np.log10(row['conc_analyt']) - np.log10(row['factor'] - 1) - np.log10(row['volume_analyt'] / (row['volume_analyt'] + row['volume_titr']))
        return ph    


class ph_curve:
    def __init__(self, conc_analyt, conc_tytr, volume_analyt):
        self.ca = conc_analyt
        self.va = volume_analyt
        self.ct = conc_tytr       
    def create_df(self):
        ca = self.ca
        va = self.va
        ct = self.ct
        a = []
        for i in range(50):
            a.append(va)
        b = []
        for i in range(50):
            b.append(ca)
        df_titr = pd.DataFrame()
        df_titr['volume_analyt'] = a
        df_titr['conc_analyt'] = b
        df_titr['conc_titr'] = ct
        c = [0]
        f = 0
        for i in range(49):
            f = f + 50/30
            c.append(f)
        df_titr['volume_titr'] = c
        df_titr['factor'] = df_titr.apply(factor, axis=1)
        return df_titr
    
    def draw_curve(self, curve_type, df_titr, const):
        if curve_type == 'str_acid':
            df_titr['ph_str_acid'] = df_titr.apply(calc_ph_strong_acid, axis=1)
            df_titr.plot(kind='line',
                x = 'factor',
                y = 'ph_str_acid',
                xlabel = 'Фактор оттитрованности',
                ylabel = 'pH',
                title = 'Кривая титрования сильной кислоты сильным основанием')
            plt.show()
        if curve_type == 'str_base':
            df_titr['ph_strong_base'] = df_titr.apply(calc_ph_str_base, axis=1)
            df_titr.plot(kind='line',
                x = 'factor',
                y = 'ph_strong_base',
                xlabel = 'Фактор оттитрованности',
                ylabel = 'pH',
                title = 'Кривая титрования сильного основания сильной кислотой.')
            plt.show()
        if curve_type == 'weak_acid':
            ka = const
            df_titr['ph'] = df_titr.apply(ph_for_low_str_acid, axis = 1, args=(ka,))
            df_titr.plot(kind='line',
                x = 'factor',
                y = 'ph',
                xlabel = 'Фактор оттитрованности',
                ylabel = 'pH',
                title = f"Кривая титрования слабой одноосоновной кислоты сильным основанием. Константа кислотности = {ka}")
            plt.show()
        if curve_type == 'weak_base':
            kb = const
            df_titr['ph_base'] = df_titr.apply(ph_for_low_base, axis = 1, args=(kb,))
            df_titr.plot(kind='line',
                x = 'factor',
                y = 'ph_base',
                xlabel = 'Фактор оттитрованности',
                ylabel = 'pH',
                title = f"Кривая титрования слабого оноосновного основания сильной кислотой. Константа основности = {kb}")
            plt.show()
    