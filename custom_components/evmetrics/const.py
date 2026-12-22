"""Constantes do EvMetrics."""

from __future__ import annotations

DOMAIN = "evmetrics"

# Dados da entrada: node_id do MQTT Discovery do app ("evmetrics_seal" para o tópico base "evmetrics/seal").
# É o identificador do dispositivo no HA e o prefixo dos unique_id ("evmetrics_seal_<CHAVE>").
CONF_NODE_ID = "node_id"
CONF_DEVICE = "device"

# Opções
CONF_SIDEBAR = "show_in_sidebar"
CONF_TITLE = "title"
CONF_IMAGE = "image"
CONF_IMAGE_UPLOAD = "image_upload"
CONF_CAMERAS = "live_cameras"

DEFAULT_SIDEBAR = True

# Arquivos do frontend (strategy e imagem do carro) servidos pela integração.
STATIC_URL = "/evmetrics_static"
STRATEGY_FILE = "evmetrics-strategy.js"
STRATEGY_TYPE = "evmetrics"  # usado no dashboard como "custom:evmetrics"

# Imagem do carro enviada pelas opções: <config>/evmetrics/<entry_id>.<ext>, servida em /evmetrics_files/.
UPLOAD_FOLDER = "evmetrics"
FILES_URL = "/evmetrics_files"

# Blueprints copiados para <config>/blueprints/automation/evmetrics/.
BLUEPRINT_FOLDER = "evmetrics"

# Versão mínima do app EvMetrics (campo sw_version do dispositivo, "EvMetrics 1.0") que publica todas as chaves que o
# dashboard e os blueprints usam. Subir junto quando o pacote passar a depender de uma chave nova.
# 1.1: câmeras pela internet (live_select, live_state, video_last, video_event).
# 1.2: autonomia estimada, dispersão/snapshots das células e evolução do balanceamento.
# 1.3: motorista provável pela posição do banco e espelhos, e última restauração do banco (driver_profile,
#      driver_seat_restore, driver_seat_restore_at).
# 1.5: rede do envio (net_route, Wi-Fi ou 4G): esconde as câmeras MJPEG da rede de casa com o carro no 4G.
# 1.6: células da bateria 12 V (battery_12v_cell1..4_v, battery_12v_flags).
# 1.7: carga e saúde da 12 V (battery_12v_soc, battery_12v_soh), no lugar dos battery_12v_cell1..4_pct do 1.6.
# 1.8: média e soma das células no topo (battery_cell_avg_full_mv, battery_cell_sum_full_v), balanceamento geral.
# 1.9: a 12 V (acima) passa mesmo a existir no HA: o 1.6 e o 1.7 só punham os valores no estado, sem o Discovery. Entram
#      também a rede AC na recarga (charging_ac_*, charging_wallbox_limit_a, charging_onboard_*) e a rotação e corrente
#      do compressor (compressor_*).
MIN_APP_VERSION = "1.9"
