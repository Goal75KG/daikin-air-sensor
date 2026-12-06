import esphome.codegen as cg
import esphome.config_validation as cv
from esphome.components import i2c, sensor, uart
from esphome.const import CONF_UART_ID

CM1106Sensor = cg.global_ns.class_("CM1106Sensor", cg.PollingComponent, sensor.Sensor)
PM2005 = cg.esphome_ns.namespace("daikin_legacy").class_(
    "PM2005", cg.PollingComponent, sensor.Sensor, i2c.I2CDevice
)
CONF_KIND = "kind"

CONFIG_SCHEMA = cv.typed_schema({
    "co2": sensor.sensor_schema(CM1106Sensor)
    .extend(uart.UART_DEVICE_SCHEMA)
    .extend(cv.polling_component_schema("10s")),
    "pm25": sensor.sensor_schema(PM2005)
    .extend(i2c.i2c_device_schema(0x28))
    .extend(cv.polling_component_schema("1s")),
}, key=CONF_KIND)


async def to_code(config):
    if config[CONF_KIND] == "co2":
        bus = await cg.get_variable(config[CONF_UART_ID])
        driver = await sensor.new_sensor(config, bus, 10000)
    else:
        driver = await sensor.new_sensor(config)
        await i2c.register_i2c_device(driver, config)
    await cg.register_component(driver, config)
