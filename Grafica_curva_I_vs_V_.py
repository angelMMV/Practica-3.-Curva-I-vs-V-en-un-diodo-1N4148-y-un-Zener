import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# ── Datos 1N4148 ─────────────────────────────────────────────────────────────
vd_4148 = [0, 0.1, 0.1998, 0.2987, 0.391, 0.4612, 0.5043, 0.5314,
           0.5502, 0.5643, 0.5755, 0.5848, 0.5926, 0.5995, 0.6055,
           0.6109, 0.6157, 0.6202, 0.6242, 0.628, 0.6315]
i_4148  = [0, 0, 0.0002, 0.0013, 0.009, 0.0388, 0.0957, 0.1686,
           0.2498, 0.3357, 0.4245, 0.5152, 0.6074, 0.7005, 0.7945,
           0.8891, 0.9843, 1.0798, 1.1758, 1.272, 1.3685]
zonas_4148 = ['Corte']*6 + ['Transición']*2 + ['Conducción']*13

# ── Datos Zener 1N4733 ────────────────────────────────────────────────────────
vz_zener = [-0.0001, 0.4999, 0.9999, 1.4999, 1.9999, 2.4999, 2.9999,
            3.4999, 3.9999, 4.2999, 4.5999, 4.7999, 4.8999, 4.9999,
            5.0499, 5.0999, 5.0999, 5.0999, 5.0999, 5.0999, 5.0999]
i_zener  = [0.0001, 0.0001, 0.0001, 0.0001, 0.0001, 0.0002, 0.0002,
            0.0002, 0.0002, 0.0002, 0.0002, 0.0002, 0.0002, 0.0001,
            0.0001, 0.0001, 0.1001, 0.4001, 0.9001, 1.4001, 1.9001]

# ═══════════════════════════════════════════════════════════════════
# Figura con 2 subplots lado a lado
# ═══════════════════════════════════════════════════════════════════
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
fig.patch.set_facecolor('#F5F7FA')

AZUL   = '#2E75B6'
VERDE  = '#4CAF50'
NARANJ = '#FF9800'
ROJO   = '#E53935'
GRIS_F = '#ECEFF1'

# ─── GRÁFICA 1: 1N4148 ──────────────────────────────────────────────────────
ax1.set_facecolor(GRIS_F)
ax1.grid(True, linestyle='--', linewidth=0.6, color='#CFD8DC', zorder=0)

# Separar por zona para colorear puntos
vd_c  = [vd_4148[i] for i in range(len(vd_4148)) if zonas_4148[i] == 'Corte']
i_c   = [i_4148[i]  for i in range(len(i_4148))  if zonas_4148[i] == 'Corte']
vd_t  = [vd_4148[i] for i in range(len(vd_4148)) if zonas_4148[i] == 'Transición']
i_t   = [i_4148[i]  for i in range(len(i_4148))  if zonas_4148[i] == 'Transición']
vd_co = [vd_4148[i] for i in range(len(vd_4148)) if zonas_4148[i] == 'Conducción']
i_co  = [i_4148[i]  for i in range(len(i_4148))  if zonas_4148[i] == 'Conducción']

ax1.plot(vd_4148, i_4148, color=AZUL, linewidth=2.2, zorder=3)
ax1.scatter(vd_c,  i_c,  color='#90A4AE', s=50, zorder=4, label='Corte')
ax1.scatter(vd_t,  i_t,  color=NARANJ,    s=50, zorder=4, label='Transición')
ax1.scatter(vd_co, i_co, color=VERDE,     s=60, zorder=4, label='Conducción', marker='D')

# Línea de umbral
ax1.axvline(x=0.6, color=ROJO, linestyle=':', linewidth=1.4, zorder=2)
ax1.text(0.595, 1.15, 'V_umbral\n≈ 0.6 V', color=ROJO, fontsize=8,
         ha='right', style='italic')

# Anotación punto clave
ax1.annotate('Inicio conducción\n(0.60 V, 0.79 mA)',
             xy=(0.6055, 0.7945), xytext=(0.52, 1.05),
             arrowprops=dict(arrowstyle='->', color='#37474F', lw=1.2),
             fontsize=8, color='#37474F',
             bbox=dict(boxstyle='round,pad=0.3', fc='white', ec='#B0BEC5'))

ax1.set_xlabel('Voltaje en el diodo  $V_D$  (V)', fontsize=11, labelpad=8)
ax1.set_ylabel('Corriente  $I$  (mA)', fontsize=11, labelpad=8)
ax1.set_title('Diodo 1N4148\nCurva I vs V — Polarización Directa',
              fontsize=12, fontweight='bold', pad=12)
ax1.legend(fontsize=9, framealpha=0.9, loc='upper left')
ax1.set_xlim(-0.02, 0.68)
ax1.set_ylim(-0.05, 1.55)
ax1.spines[['top','right']].set_visible(False)

# ─── GRÁFICA 2: Zener 1N4733 ────────────────────────────────────────────────
ax2.set_facecolor(GRIS_F)
ax2.grid(True, linestyle='--', linewidth=0.6, color='#CFD8DC', zorder=0)

idx_blo  = [i for i in range(len(vz_zener)) if i <= 9]
idx_pre  = [i for i in range(len(vz_zener)) if i in [10,11,12]]
idx_reg  = [i for i in range(len(vz_zener)) if i >= 13]

ax2.plot(vz_zener, i_zener, color='#6A1B9A', linewidth=2.2, zorder=3)
ax2.scatter([vz_zener[i] for i in idx_blo], [i_zener[i] for i in idx_blo],
            color='#90A4AE', s=50, zorder=4, label='Bloqueo')
ax2.scatter([vz_zener[i] for i in idx_pre], [i_zener[i] for i in idx_pre],
            color=NARANJ, s=55, zorder=4, label='Pre-ruptura')
ax2.scatter([vz_zener[i] for i in idx_reg], [i_zener[i] for i in idx_reg],
            color=ROJO, s=60, zorder=4, label='Regulación Zener', marker='D')

# Línea de Vz
ax2.axvline(x=5.1, color='#6A1B9A', linestyle=':', linewidth=1.4, zorder=2)
ax2.text(5.08, 1.65, '$V_Z$ ≈ 5.1 V', color='#6A1B9A', fontsize=8.5,
         ha='right', style='italic')

# Anotación codo Zener
ax2.annotate('Codo Zener\n(5.10 V, 0.10 mA)',
             xy=(5.0999, 0.1001), xytext=(4.2, 0.55),
             arrowprops=dict(arrowstyle='->', color='#37474F', lw=1.2),
             fontsize=8, color='#37474F',
             bbox=dict(boxstyle='round,pad=0.3', fc='white', ec='#B0BEC5'))

# Anotación zona de regulación
ax2.annotate('Zona de regulación\n$V_Z$ permanece constante',
             xy=(5.0999, 1.4001), xytext=(3.8, 1.55),
             arrowprops=dict(arrowstyle='->', color='#6A1B9A', lw=1.2),
             fontsize=8, color='#6A1B9A',
             bbox=dict(boxstyle='round,pad=0.3', fc='#F3E5F5', ec='#CE93D8'))

ax2.set_xlabel('Voltaje en el diodo  $V_Z$  (V)', fontsize=11, labelpad=8)
ax2.set_ylabel('Corriente  $I$  (mA)', fontsize=11, labelpad=8)
ax2.set_title('Diodo Zener 1N4733\nCurva I vs V — Polarización Inversa',
              fontsize=12, fontweight='bold', pad=12)
ax2.legend(fontsize=9, framealpha=0.9, loc='upper left')
ax2.set_xlim(-0.2, 5.4)
ax2.set_ylim(-0.05, 2.1)
ax2.spines[['top','right']].set_visible(False)

# ─── Título general ──────────────────────────────────────────────────────────
fig.suptitle('Curvas Características I vs V — Diodo 1N4148 y Zener 1N4733',
             fontsize=14, fontweight='bold', y=1.01)

plt.tight_layout(pad=2.5)
plt.savefig('/mnt/user-data/outputs/Curva_IV_Diodos.png',
            dpi=180, bbox_inches='tight', facecolor=fig.get_facecolor())
print("Guardado.")
