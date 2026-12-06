import esphome.codegen as cg
import esphome.config_validation as cv
from esphome.components import sensor, uart
from esphome.const import CONF_ID, CONF_UART_ID

DEPENDENCIES = ["uart", "sensor"]

CONF_CH2O_SENSOR = "ch2o_sensor"
WinsenZE08Sensor = cg.global_ns.class_("WinsenZE08Sensor", cg.PollingComponent)

CONFIG_SCHEMA = cv.Schema({
    cv.GenerateID(): cv.declare_id(WinsenZE08Sensor),
    cv.Required(CONF_CH2O_SENSOR): cv.use_id(sensor.Sensor),
}).extend(uart.UART_DEVICE_SCHEMA).extend(cv.polling_component_schema("5s"))


async def to_code(config):
    bus = await cg.get_variable(config[CONF_UART_ID])
    output = await cg.get_variable(config[CONF_CH2O_SENSOR])
    driver = cg.new_Pvariable(config[CONF_ID], bus, output)
    await cg.register_component(driver, config)
