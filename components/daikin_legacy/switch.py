import esphome.codegen as cg
import esphome.config_validation as cv
from esphome.components import switch, uart
from esphome.const import CONF_UART_ID

CM1106CalibrateSwitch = cg.global_ns.class_(
    "CM1106CalibrateSwitch", cg.Component, switch.Switch
)
CONFIG_SCHEMA = (
    switch.switch_schema(CM1106CalibrateSwitch)
    .extend(uart.UART_DEVICE_SCHEMA)
    .extend(cv.COMPONENT_SCHEMA)
)


async def to_code(config):
    bus = await cg.get_variable(config[CONF_UART_ID])
    driver = await switch.new_switch(config, bus)
    await cg.register_component(driver, config)
