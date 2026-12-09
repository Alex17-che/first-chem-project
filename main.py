from src.calc import ph_curve

const = 10**-5

ph_cur = ph_curve(conc_analyt = 0.1, conc_tytr = 0.1, volume_analyt = 50)

df_titr = ph_cur.create_df()

# Значения для curve_type: str_acid, str_base, weak_acid, weak_base

ph_cur.draw_curve(curve_type = 'weak_base', df_titr=df_titr, const=const)