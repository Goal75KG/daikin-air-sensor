#pragma once

#include "esphome/components/i2c/i2c.h"
#include "esphome/components/sensor/sensor.h"
#include "esphome/core/component.h"

namespace esphome::daikin_legacy {

class PM2005 : public PollingComponent, public sensor::Sensor, public i2c::I2CDevice {
 public:
  void update() override {
    uint8_t frame[12];
    if (this->read(frame, sizeof(frame)) != i2c::ERROR_OK)
      return;

    const uint8_t previous_status = this->sensor_status_;
    this->sensor_status_ = frame[3];
    if (this->sensor_status_ == 0x80 && previous_status != 0x80) {
      const uint16_t pm25 = (uint16_t(frame[6]) << 8) | frame[7];
      this->publish_state(pm25);
    }
  }

 protected:
  uint8_t sensor_status_{0};
};

}  // namespace esphome::daikin_legacy
