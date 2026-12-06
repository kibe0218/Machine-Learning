# 求められている情報
REQUIRED_COLUMN = [
    "timestamp",
    "outside_temp",
    "inside_temp"
]

# センサ配置
SENSOR_MAPPING = {
    "thermistor_outside": {
        "value": "outside_temp", 
        "id": "outside_id"
    },
    "thermistor_inside": {
        "value": "inside_temp",
        "id": "inside_id"
    }
}