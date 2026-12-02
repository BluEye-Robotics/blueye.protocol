# -*- coding: utf-8 -*-
# Copyright 2024 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
from __future__ import annotations

from typing import MutableMapping, MutableSequence

import proto  # type: ignore

from blueye.protocol.types import aquatroll
from blueye.protocol.types import message_formats
from blueye.protocol.types import mission_planning
from blueye.protocol.types import slam


__protobuf__ = proto.module(
    package='blueye.protocol',
    manifest={
        'AttitudeTel',
        'MagneticDeclinationTel',
        'AltitudeTel',
        'ForwardDistanceTel',
        'DvlVelocityTel',
        'PositionEstimateTel',
        'DepthTel',
        'ReferenceTel',
        'ReferenceAutoPilotTel',
        'MissionStatusTel',
        'NotificationTel',
        'InstructionResultTel',
        'MissionRulesTel',
        'ControlForceTel',
        'ControllerHealthTel',
        'LightsTel',
        'GuestPortLightsTel',
        'LaserTel',
        'PilotGPSPositionTel',
        'GnssStatusTel',
        'RecordStateTel',
        'TimeLapseStateTel',
        'BatteryTel',
        'BatteryBQ40Z50Tel',
        'DiveTimeTel',
        'DroneTimeTel',
        'WaterTemperatureTel',
        'CPUTemperatureTel',
        'CanisterBottomTemperatureTel',
        'CanisterBottomHumidityTel',
        'PowerCanisterTel',
        'VideoStorageSpaceTel',
        'RemovableStorageTel',
        'DataStorageSpaceTel',
        'CalibrationStateTel',
        'TiltStabilizationTel',
        'IperfTel',
        'NStreamersTel',
        'TiltAngleTel',
        'DroneInfoTel',
        'ErrorFlagsTel',
        'ControlModeTel',
        'ThicknessGaugeTel',
        'CpProbeTel',
        'AquaTrollProbeMetadataTel',
        'AquaTrollSensorMetadataTel',
        'AquaTrollSensorParametersTel',
        'ConnectedClientsTel',
        'GenericServoTel',
        'MultibeamServoTel',
        'GripperTel',
        'GripperInfoTel',
        'GripperDiagnosticsTel',
        'GuestPortCurrentTel',
        'CalibratedImuTel',
        'Imu1Tel',
        'Imu2Tel',
        'CompassEmiTel',
        'ImuHpTel',
        'CalibratedImuHpTel',
        'MedusaSpectrometerDataTel',
        'MultibeamPingTel',
        'MultibeamConfigTel',
        'MultibeamDiscoveryTel',
        'CPUInfoTel',
        'SystemPerformanceInfoTel',
        'SurfaceUnitTel',
        'LogEntryTel',
        'ObjectDetectionsTel',
        'TurbidityFilterTel',
        'ColorCorrectionTel',
        'MarineSnowFilterTel',
        'CameraPanTiltZoomTel',
        'SotStateTel',
        'AnnotationTel',
        'SlamPoseTel',
        'SlamMapUpdateTel',
        'SlamScanTel',
        'SlamMapTel',
        'SlamStatusTel',
        'SlamBaseMapTel',
    },
)


class AttitudeTel(proto.Message):
    r"""Receive the current attitude of the drone.

    Attributes:
        attitude (blueye.protocol.types.Attitude):
            The attitude of the drone.
    """

    attitude: message_formats.Attitude = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.Attitude,
    )


class MagneticDeclinationTel(proto.Message):
    r"""Current Magnetic Declination status. Used to get true North
    compass readings based on location.

    Attributes:
        magnetic_declination (blueye.protocol.types.MagneticDeclination):
            The current magnetic declination status of
            the drone.
    """

    magnetic_declination: message_formats.MagneticDeclination = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.MagneticDeclination,
    )


class AltitudeTel(proto.Message):
    r"""Receive the current altitude of the drone.

    Attributes:
        altitude (blueye.protocol.types.Altitude):
            The altitude of the drone.
    """

    altitude: message_formats.Altitude = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.Altitude,
    )


class ForwardDistanceTel(proto.Message):
    r"""Distance to an object in front of the drone when a 1D pinger
    is mounted forwards.

    Attributes:
        forward_distance (blueye.protocol.types.ForwardDistance):
            The distance to an object in front of the
            drone.
    """

    forward_distance: message_formats.ForwardDistance = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.ForwardDistance,
    )


class DvlVelocityTel(proto.Message):
    r"""Dvl raw sensor data.

    Attributes:
        dvl_velocity (blueye.protocol.types.DvlVelocity):
            Dvl velocity data.
    """

    dvl_velocity: message_formats.DvlVelocity = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.DvlVelocity,
    )


class PositionEstimateTel(proto.Message):
    r"""Position estimate of the drone if a DVL or a positioning
    system is available.

    Attributes:
        position_estimate (blueye.protocol.types.PositionEstimate):
            Position estimate of the drone.
    """

    position_estimate: message_formats.PositionEstimate = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.PositionEstimate,
    )


class DepthTel(proto.Message):
    r"""Measurement of the drones position relative to the sea
    surface.

    Attributes:
        depth (blueye.protocol.types.Depth):
            The depth of the drone.
    """

    depth: message_formats.Depth = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.Depth,
    )


class ReferenceTel(proto.Message):
    r"""Reference signals indicating desired states.

    Attributes:
        reference (blueye.protocol.types.Reference):
            Reference signals.
    """

    reference: message_formats.Reference = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.Reference,
    )


class ReferenceAutoPilotTel(proto.Message):
    r"""Reference for the auto pilot when a mission is active.

    Attributes:
        reference_auto_pilot (blueye.protocol.types.ReferenceAutoPilot):
            Reference for the auto pilot.
    """

    reference_auto_pilot: mission_planning.ReferenceAutoPilot = proto.Field(
        proto.MESSAGE,
        number=1,
        message=mission_planning.ReferenceAutoPilot,
    )


class MissionStatusTel(proto.Message):
    r"""Mission status from the mission supervisor.

    Attributes:
        mission_status (blueye.protocol.types.MissionStatus):
            Mission status.
    """

    mission_status: mission_planning.MissionStatus = proto.Field(
        proto.MESSAGE,
        number=1,
        message=mission_planning.MissionStatus,
    )


class NotificationTel(proto.Message):
    r"""Notification from the control system.

    Attributes:
        notification (blueye.protocol.types.Notification):
            Notification from the control system.
    """

    notification: message_formats.Notification = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.Notification,
    )


class InstructionResultTel(proto.Message):
    r"""Result of an instruction started with RunInstructionCtrl.

    Published when the instruction is accepted or rejected, and
    again when it completes, fails or is cancelled.

    Attributes:
        result (blueye.protocol.types.InstructionResult):
            Result of the instruction.
    """

    result: mission_planning.InstructionResult = proto.Field(
        proto.MESSAGE,
        number=1,
        message=mission_planning.InstructionResult,
    )


class MissionRulesTel(proto.Message):
    r"""State of the mission rules.

    Attributes:
        rules (MutableSequence[blueye.protocol.types.MissionRuleStatus]):
            One entry per rule.
    """

    rules: MutableSequence[mission_planning.MissionRuleStatus] = proto.RepeatedField(
        proto.MESSAGE,
        number=1,
        message=mission_planning.MissionRuleStatus,
    )


class ControlForceTel(proto.Message):
    r"""Control force in all directions.

    Attributes:
        control_force (blueye.protocol.types.ControlForce):
            Control force in all directions.
    """

    control_force: message_formats.ControlForce = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.ControlForce,
    )


class ControllerHealthTel(proto.Message):
    r"""Controller health indicating the load of the controller, used
    to set a color in the heading and depth bar.

    Attributes:
        controller_health (blueye.protocol.types.ControllerHealth):
            Controller health.
    """

    controller_health: message_formats.ControllerHealth = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.ControllerHealth,
    )


class LightsTel(proto.Message):
    r"""Receive the status of the main lights of the drone.

    Attributes:
        lights (blueye.protocol.types.Lights):
            Main light status.
    """

    lights: message_formats.Lights = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.Lights,
    )


class GuestPortLightsTel(proto.Message):
    r"""Receive the status of any guest port lights connected to the
    drone.

    Attributes:
        lights (blueye.protocol.types.Lights):
            Guest port light status.
    """

    lights: message_formats.Lights = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.Lights,
    )


class LaserTel(proto.Message):
    r"""Receive the status of any lasers connected to the drone.

    Attributes:
        laser (blueye.protocol.types.Laser):
            Laser status.
        laser_detection (blueye.protocol.types.LaserDetection):
            Detection of the laser by the computer vision
            pipeline. Only
    """

    laser: message_formats.Laser = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.Laser,
    )
    laser_detection: message_formats.LaserDetection = proto.Field(
        proto.MESSAGE,
        number=2,
        message=message_formats.LaserDetection,
    )


class PilotGPSPositionTel(proto.Message):
    r"""Pilot position (originating from device GPS) for logging.

    Attributes:
        position (blueye.protocol.types.LatLongPosition):
            The GPS position of the pilot.
    """

    position: message_formats.LatLongPosition = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.LatLongPosition,
    )


class GnssStatusTel(proto.Message):
    r"""Status of the onboard Blueye GNSS receiver and its driver.

    Attributes:
        gnss_status (blueye.protocol.types.GnssStatus):
            Status of the Blueye GNSS receiver.
    """

    gnss_status: message_formats.GnssStatus = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.GnssStatus,
    )


class RecordStateTel(proto.Message):
    r"""Record state from the drone.

    Attributes:
        record_state (blueye.protocol.types.RecordState):
            Record state.
    """

    record_state: message_formats.RecordState = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.RecordState,
    )


class TimeLapseStateTel(proto.Message):
    r"""Time-lapse state from the drone.

    Attributes:
        time_lapse_state (blueye.protocol.types.TimeLapseState):
            Time-lapse state.
    """

    time_lapse_state: message_formats.TimeLapseState = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.TimeLapseState,
    )


class BatteryTel(proto.Message):
    r"""Receive essential information about the battery status.

    On models with two batteries running in parallel (e.g. the X7),
    second_battery holds the essential information for the second
    battery. When only a single battery is used, second_battery is
    undefined (not set).

    Attributes:
        battery (blueye.protocol.types.Battery):
            Essential battery information.
        second_battery (blueye.protocol.types.Battery):
            Second battery, when present. Not set if only
            one battery is used.
    """

    battery: message_formats.Battery = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.Battery,
    )
    second_battery: message_formats.Battery = proto.Field(
        proto.MESSAGE,
        number=2,
        message=message_formats.Battery,
    )


class BatteryBQ40Z50Tel(proto.Message):
    r"""Receive detailed information about a battery using the BQ40Z50
    battery management system.

    On models with two batteries running in parallel (e.g. the X7),
    second_battery holds the detailed information for the second
    battery. When only a single battery is used, second_battery is
    undefined (not set).

    Attributes:
        battery (blueye.protocol.types.BatteryBQ40Z50):
            Detailed battery information.
        second_battery (blueye.protocol.types.BatteryBQ40Z50):
            Second battery, when present. Not set if only
            one battery is used.
    """

    battery: message_formats.BatteryBQ40Z50 = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.BatteryBQ40Z50,
    )
    second_battery: message_formats.BatteryBQ40Z50 = proto.Field(
        proto.MESSAGE,
        number=2,
        message=message_formats.BatteryBQ40Z50,
    )


class DiveTimeTel(proto.Message):
    r"""Receive the dive time of the drone.

    Attributes:
        dive_time (blueye.protocol.types.DiveTime):
            The current dive time of the drone.
    """

    dive_time: message_formats.DiveTime = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.DiveTime,
    )


class DroneTimeTel(proto.Message):
    r"""Receive time information from the drone.

    Attributes:
        real_time_clock (blueye.protocol.types.SystemTime):
            The real-time clock of the drone.
        monotonic_clock (blueye.protocol.types.SystemTime):
            The monotonic clock of the drone (time since
            power on).
    """

    real_time_clock: message_formats.SystemTime = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.SystemTime,
    )
    monotonic_clock: message_formats.SystemTime = proto.Field(
        proto.MESSAGE,
        number=2,
        message=message_formats.SystemTime,
    )


class WaterTemperatureTel(proto.Message):
    r"""Water temperature from the depth sensor.

    Attributes:
        temperature (blueye.protocol.types.WaterTemperature):
            Water temperature.
    """

    temperature: message_formats.WaterTemperature = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.WaterTemperature,
    )


class CPUTemperatureTel(proto.Message):
    r"""Drone CPU temperature

    Attributes:
        temperature (blueye.protocol.types.CPUTemperature):
            CPU temperature.
    """

    temperature: message_formats.CPUTemperature = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.CPUTemperature,
    )


class CanisterBottomTemperatureTel(proto.Message):
    r"""Receive temperature information from the bottom canister.

    Attributes:
        temperature (blueye.protocol.types.CanisterTemperature):
            Temperature information.
    """

    temperature: message_formats.CanisterTemperature = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.CanisterTemperature,
    )


class CanisterBottomHumidityTel(proto.Message):
    r"""Receive humidity information from the bottom canister.

    Attributes:
        humidity (blueye.protocol.types.CanisterHumidity):
            Humidity information.
    """

    humidity: message_formats.CanisterHumidity = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.CanisterHumidity,
    )


class PowerCanisterTel(proto.Message):
    r"""Receive sensor readings from the X7 power canister at 1 Hz.

    Attributes:
        power_canister (blueye.protocol.types.PowerCanister):
            Front and rear ESC-board sensor readings.
    """

    power_canister: message_formats.PowerCanister = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.PowerCanister,
    )


class VideoStorageSpaceTel(proto.Message):
    r"""Video storage info.

    Attributes:
        storage_space (blueye.protocol.types.StorageSpace):
            Internal Video storage information.
        removable_space (blueye.protocol.types.StorageSpace):
            Removable Video storage information. Can be
            empty.
    """

    storage_space: message_formats.StorageSpace = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.StorageSpace,
    )
    removable_space: message_formats.StorageSpace = proto.Field(
        proto.MESSAGE,
        number=2,
        message=message_formats.StorageSpace,
    )


class RemovableStorageTel(proto.Message):
    r"""Information about removable storage device.

    Attributes:
        storage_device (blueye.protocol.types.RemovableStorageDevice):
            Information about the storage device (such as
            partitions)
    """

    storage_device: message_formats.RemovableStorageDevice = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.RemovableStorageDevice,
    )


class DataStorageSpaceTel(proto.Message):
    r"""Data storage info.

    Attributes:
        storage_space (blueye.protocol.types.StorageSpace):
            Data storage information.
    """

    storage_space: message_formats.StorageSpace = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.StorageSpace,
    )


class CalibrationStateTel(proto.Message):
    r"""Calibration state used for calibration routine.

    Attributes:
        calibration_state (blueye.protocol.types.CalibrationState):
            Calibration state.
    """

    calibration_state: message_formats.CalibrationState = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.CalibrationState,
    )


class TiltStabilizationTel(proto.Message):
    r"""Tilt stabilization state.

    Attributes:
        state (blueye.protocol.types.TiltStabilizationState):
            Tilt stabilization state.
    """

    state: message_formats.TiltStabilizationState = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.TiltStabilizationState,
    )


class IperfTel(proto.Message):
    r"""Iperf indicates the available bandwidth on the tether from
    drone to surface unit.

    Attributes:
        status (blueye.protocol.types.IperfStatus):
            Information about the available bandwidth.
    """

    status: message_formats.IperfStatus = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.IperfStatus,
    )


class NStreamersTel(proto.Message):
    r"""Number of connected clients streaming video.

    Attributes:
        n_streamers (blueye.protocol.types.NStreamers):
            Information about the number of connected
            clients.
    """

    n_streamers: message_formats.NStreamers = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.NStreamers,
    )


class TiltAngleTel(proto.Message):
    r"""Tilt angle state on main camera.

    Attributes:
        angle (blueye.protocol.types.TiltAngle):
            Main camera tilt angle.
    """

    angle: message_formats.TiltAngle = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.TiltAngle,
    )


class DroneInfoTel(proto.Message):
    r"""Receive metadata and information about the connected drone.

    Attributes:
        drone_info (blueye.protocol.types.DroneInfo):
            Various metadata such as software versions
            and serial number.
    """

    drone_info: message_formats.DroneInfo = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.DroneInfo,
    )


class ErrorFlagsTel(proto.Message):
    r"""Receive currently set error flags.

    Attributes:
        error_flags (blueye.protocol.types.ErrorFlags):
            Currently set error flags on the drone.
    """

    error_flags: message_formats.ErrorFlags = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.ErrorFlags,
    )


class ControlModeTel(proto.Message):
    r"""Receive the current state of the control system.

    Attributes:
        state (blueye.protocol.types.ControlMode):
            State of the control system.
    """

    state: message_formats.ControlMode = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.ControlMode,
    )


class ThicknessGaugeTel(proto.Message):
    r"""Thickness gauge measurement telemetry message.

    Attributes:
        thickness_gauge (blueye.protocol.types.ThicknessGauge):
            Thickness measurement with a cygnus gauge.
    """

    thickness_gauge: message_formats.ThicknessGauge = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.ThicknessGauge,
    )


class CpProbeTel(proto.Message):
    r"""Cathodic Protection Potential probe telemetry message

    Attributes:
        cp_probe (blueye.protocol.types.CpProbe):
            Reading from cp probe.
    """

    cp_probe: message_formats.CpProbe = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.CpProbe,
    )


class AquaTrollProbeMetadataTel(proto.Message):
    r"""Metadata from the In-Situ Aqua Troll probe's common registers

    Attributes:
        probe (blueye.protocol.types.AquaTrollProbeMetadata):
            AquaTroll message containing sensor array.
    """

    probe: aquatroll.AquaTrollProbeMetadata = proto.Field(
        proto.MESSAGE,
        number=1,
        message=aquatroll.AquaTrollProbeMetadata,
    )


class AquaTrollSensorMetadataTel(proto.Message):
    r"""Metadata from a single sensor from In-Situ Aqua Troll probe

    Attributes:
        sensors (blueye.protocol.types.AquaTrollSensorMetadataArray):
            AquaTroll message containing sensor array.
    """

    sensors: aquatroll.AquaTrollSensorMetadataArray = proto.Field(
        proto.MESSAGE,
        number=1,
        message=aquatroll.AquaTrollSensorMetadataArray,
    )


class AquaTrollSensorParametersTel(proto.Message):
    r"""Single sensor from In-Situ Aqua Troll probe

    Attributes:
        sensors (blueye.protocol.types.AquaTrollSensorParametersArray):
            AquaTroll message containing parameter array.
    """

    sensors: aquatroll.AquaTrollSensorParametersArray = proto.Field(
        proto.MESSAGE,
        number=1,
        message=aquatroll.AquaTrollSensorParametersArray,
    )


class ConnectedClientsTel(proto.Message):
    r"""List of connected clients telemetry message.

    Attributes:
        client_id_in_control (int):
            The client id of the client in control.
        connected_clients (MutableSequence[blueye.protocol.types.ConnectedClient]):
            List of connected clients.
    """

    client_id_in_control: int = proto.Field(
        proto.UINT32,
        number=1,
    )
    connected_clients: MutableSequence[message_formats.ConnectedClient] = proto.RepeatedField(
        proto.MESSAGE,
        number=2,
        message=message_formats.ConnectedClient,
    )


class GenericServoTel(proto.Message):
    r"""State of a generic servo.

    Attributes:
        servo (blueye.protocol.types.GenericServo):
            Servo state.
        set_point (float):
            Servo set point (0..1).
    """

    servo: message_formats.GenericServo = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.GenericServo,
    )
    set_point: float = proto.Field(
        proto.FLOAT,
        number=2,
    )


class MultibeamServoTel(proto.Message):
    r"""State of the servo installed in the multibeam.

    Attributes:
        servo (blueye.protocol.types.MultibeamServo):
            Multibeam servo state.
        set_point (float):
            Servo set point (-30..30).
    """

    servo: message_formats.MultibeamServo = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.MultibeamServo,
    )
    set_point: float = proto.Field(
        proto.FLOAT,
        number=2,
    )


class GripperTel(proto.Message):
    r"""State of a gripper, published while one is connected.

    Attributes:
        gripper (blueye.protocol.types.Gripper):
            Gripper state.
    """

    gripper: message_formats.Gripper = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.Gripper,
    )


class GripperInfoTel(proto.Message):
    r"""Identity of a gripper, published every minute for each
    connected gripper. With several grippers, GetTelemetryReq
    returns the one that published last: its guest port tells which.

    Attributes:
        gripper_info (blueye.protocol.types.GripperInfo):
            Gripper identity.
    """

    gripper_info: message_formats.GripperInfo = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.GripperInfo,
    )


class GripperDiagnosticsTel(proto.Message):
    r"""Health of a gripper, published every few seconds for each
    connected gripper that reports it. With several grippers,
    GetTelemetryReq returns the one that published last: its guest
    port tells which.

    Attributes:
        gripper_diagnostics (blueye.protocol.types.GripperDiagnostics):
            Gripper diagnostics.
    """

    gripper_diagnostics: message_formats.GripperDiagnostics = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.GripperDiagnostics,
    )


class GuestPortCurrentTel(proto.Message):
    r"""GuestPort current readings.

    Attributes:
        current (blueye.protocol.types.GuestPortCurrent):
            Guest port current readings.
    """

    current: message_formats.GuestPortCurrent = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.GuestPortCurrent,
    )


class CalibratedImuTel(proto.Message):
    r"""Calibrated IMU data.

    Attributes:
        imu (blueye.protocol.types.Imu):
            Calibrated IMU data.
    """

    imu: message_formats.Imu = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.Imu,
    )


class Imu1Tel(proto.Message):
    r"""Raw IMU data from IMU 1

    Attributes:
        imu (blueye.protocol.types.Imu):
            Raw IMU data.
    """

    imu: message_formats.Imu = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.Imu,
    )


class Imu2Tel(proto.Message):
    r"""Raw IMU data from IMU 2

    Attributes:
        imu (blueye.protocol.types.Imu):
            Raw IMU data.
    """

    imu: message_formats.Imu = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.Imu,
    )


class CompassEmiTel(proto.Message):
    r"""Compass EMI compensation on an X3 Ultra: the rail currents
    and the offset subtracted from each compass.

    Attributes:
        compass_emi (blueye.protocol.types.CompassEmi):
            Compass EMI compensation.
    """

    compass_emi: message_formats.CompassEmi = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.CompassEmi,
    )


class ImuHpTel(proto.Message):
    r"""Raw IMU data from High Precision IMU

    Attributes:
        imu (blueye.protocol.types.Imu):
            Raw High Precision IMU data (no magnetometer)
    """

    imu: message_formats.Imu = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.Imu,
    )


class CalibratedImuHpTel(proto.Message):
    r"""Calibrated High Precision IMU data

    Attributes:
        imu (blueye.protocol.types.Imu):
            Calibrated High Precision IMU (no
            magnetometer)
    """

    imu: message_formats.Imu = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.Imu,
    )


class MedusaSpectrometerDataTel(proto.Message):
    r"""Medusa gamma ray sensor spectrometer data.

    Attributes:
        data (blueye.protocol.types.MedusaSpectrometerData):
            Medusa gamma ray sensor spectrometer data.
    """

    data: message_formats.MedusaSpectrometerData = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.MedusaSpectrometerData,
    )


class MultibeamPingTel(proto.Message):
    r"""Multibeam sonar ping data.

    Attributes:
        ping (blueye.protocol.types.MultibeamPing):
            Ping data from a multibeam sonar.
    """

    ping: message_formats.MultibeamPing = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.MultibeamPing,
    )


class MultibeamConfigTel(proto.Message):
    r"""Multibeam sonar config.

    Attributes:
        config (blueye.protocol.types.MultibeamConfig):
            Config data from a multibeam sonar.
    """

    config: message_formats.MultibeamConfig = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.MultibeamConfig,
    )


class MultibeamDiscoveryTel(proto.Message):
    r"""Multibeam sonar status message.

    Attributes:
        discovery (blueye.protocol.types.MultibeamDiscovery):
            Discovery data from a multibeam sonar.
    """

    discovery: message_formats.MultibeamDiscovery = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.MultibeamDiscovery,
    )


class CPUInfoTel(proto.Message):
    r"""Information about CPU and memory usage (deprecated, use
    SystemPerformanceInfoTel instead).

    Attributes:
        cpu_info (blueye.protocol.types.CPUInfo):
            CPU information.
    """

    cpu_info: message_formats.CPUInfo = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.CPUInfo,
    )


class SystemPerformanceInfoTel(proto.Message):
    r"""System performance telemetry message.

    Comprehensive performance metrics including per-core CPU, GPU,
    DLA, memory, thermals, and video codec utilization.

    Attributes:
        system_performance_info (blueye.protocol.types.SystemPerformanceInfo):
            System performance information.
    """

    system_performance_info: message_formats.SystemPerformanceInfo = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.SystemPerformanceInfo,
    )


class SurfaceUnitTel(proto.Message):
    r"""Surface Unit telemetry message.

    Attributes:
        battery_info (blueye.protocol.types.SurfaceUnitBatteryInfo):
            Battery information.
        version_info (blueye.protocol.types.SurfaceUnitVersionInfo):
            Version information.
    """

    battery_info: message_formats.SurfaceUnitBatteryInfo = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.SurfaceUnitBatteryInfo,
    )
    version_info: message_formats.SurfaceUnitVersionInfo = proto.Field(
        proto.MESSAGE,
        number=2,
        message=message_formats.SurfaceUnitVersionInfo,
    )


class LogEntryTel(proto.Message):
    r"""Log entry telemetry message.

    This message has `oneof`_ fields (mutually exclusive fields).
    For each oneof, at most one member field can be set at the same time.
    Setting any member of the oneof automatically clears all other
    members.

    .. _oneof: https://proto-plus-python.readthedocs.io/en/stable/fields.html#oneofs-mutually-exclusive-fields

    Attributes:
        blunux (blueye.protocol.types.LogEntry):
            Blunux log entry.

            This field is a member of `oneof`_ ``log_entry``.
        kernel (blueye.protocol.types.KernelLogEntry):
            Kernel log entry.

            This field is a member of `oneof`_ ``log_entry``.
    """

    blunux: message_formats.LogEntry = proto.Field(
        proto.MESSAGE,
        number=1,
        oneof='log_entry',
        message=message_formats.LogEntry,
    )
    kernel: message_formats.KernelLogEntry = proto.Field(
        proto.MESSAGE,
        number=2,
        oneof='log_entry',
        message=message_formats.KernelLogEntry,
    )


class ObjectDetectionsTel(proto.Message):
    r"""Object detections from all active computer vision models.

    Attributes:
        model_detections (MutableSequence[blueye.protocol.types.ModelDetections]):
            Per-model detection results.
    """

    model_detections: MutableSequence[message_formats.ModelDetections] = proto.RepeatedField(
        proto.MESSAGE,
        number=1,
        message=message_formats.ModelDetections,
    )


class TurbidityFilterTel(proto.Message):
    r"""Turbidity filter settings telemetry message.

    Message is published when the filter settings are changed.

    Attributes:
        turbidity_filter (blueye.protocol.types.FilterMessage):
            Turbidity filter settings.
    """

    turbidity_filter: message_formats.FilterMessage = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.FilterMessage,
    )


class ColorCorrectionTel(proto.Message):
    r"""Color correction settings telemetry message.

    Message is published when the filter settings are changed.

    Attributes:
        color_correction_filter (blueye.protocol.types.FilterMessage):
            Color correction settings.
    """

    color_correction_filter: message_formats.FilterMessage = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.FilterMessage,
    )


class MarineSnowFilterTel(proto.Message):
    r"""Marine snow filter settings telemetry message.

    Message is published when the filter settings are changed.

    Attributes:
        marine_snow_filter (blueye.protocol.types.FilterMessage):
            Marine snow filter settings.
        frames (blueye.protocol.types.MarineSnowFilterFrames):
            Frames that the filter compares with.
    """

    marine_snow_filter: message_formats.FilterMessage = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.FilterMessage,
    )
    frames: message_formats.MarineSnowFilterFrames = proto.Field(
        proto.MESSAGE,
        number=2,
        message=message_formats.MarineSnowFilterFrames,
    )


class CameraPanTiltZoomTel(proto.Message):
    r"""Digital pan, tilt, and zoom telemetry from the main camera.

    Reports the actual pan, tilt, and zoom state of the camera. Only
    supported on X3 Ultra.

    Attributes:
        camera_pan_tilt_zoom (blueye.protocol.types.CameraPanTiltZoom):
            Current pan, tilt, and zoom state.
    """

    camera_pan_tilt_zoom: message_formats.CameraPanTiltZoom = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.CameraPanTiltZoom,
    )


class SotStateTel(proto.Message):
    r"""Single-object tracking (SOT) state telemetry from the
    computer vision pipeline.
    Reports the current tracking state and the tracked bounding box
    when active. Published periodically while the SOT pipeline is
    running.

    Attributes:
        sot_state (blueye.protocol.types.SotState):
            Current SOT state and bounding box.
    """

    sot_state: message_formats.SotState = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.SotState,
    )


class AnnotationTel(proto.Message):
    r"""An annotation that now exists on the dive.

    Either added by a client (the drone echoes its AnnotationCtrl
    here, source APP) or emitted by the drone itself (source DRONE);
    CLOUD is the post-dive Blueye Cloud path and is not seen here.
    Published to every connected client and written to the dive
    logfile. A late-joining client can fetch the most recent one
    with GetTelemetryReq("AnnotationTel").

    Attributes:
        annotation (blueye.protocol.types.Annotation):
            The annotation that was added.
    """

    annotation: message_formats.Annotation = proto.Field(
        proto.MESSAGE,
        number=1,
        message=message_formats.Annotation,
    )


class SlamPoseTel(proto.Message):
    r"""SLAM estimate of its platform's pose (SlamMapFrame.platform:
    the drone's, each sensor on it at its mount, which the estimate
    carries; or, without a known mount, the sensor's own).

    Published for every scan on the SLAM publisher, not the main
    telemetry socket.

    Attributes:
        estimate (blueye.protocol.types.SlamPoseEstimate):
            The pose estimate.
    """

    estimate: slam.SlamPoseEstimate = proto.Field(
        proto.MESSAGE,
        number=1,
        message=slam.SlamPoseEstimate,
    )


class SlamMapUpdateTel(proto.Message):
    r"""A change to the SLAM map: new keyframes and submap content,
    or a corrected trajectory.
    Published on the SLAM publisher. A client applies the updates
    that follow the map it holds (SlamMapTel); one it missed it asks
    for again (GetSlamMapReq).

    Attributes:
        update (blueye.protocol.types.SlamMapUpdate):
            The change.
    """

    update: slam.SlamMapUpdate = proto.Field(
        proto.MESSAGE,
        number=1,
        message=slam.SlamMapUpdate,
    )


class SlamScanTel(proto.Message):
    r"""The latest scan placed in the SLAM map.

    Published on the SLAM publisher for live display; not part of
    the map.

    Attributes:
        scan (blueye.protocol.types.SlamScan):
            The scan.
    """

    scan: slam.SlamScan = proto.Field(
        proto.MESSAGE,
        number=1,
        message=slam.SlamScan,
    )


class SlamMapTel(proto.Message):
    r"""The whole SLAM map, or a part of it (SlamMap.part).

    Published on the SLAM publisher when a client asks for it
    (GetSlamMapReq). A client subscribes, asks, keeps the updates
    that arrive meanwhile, and applies those that follow the map's
    sequence once it has all of its parts (put together as SlamMap
    says: repeated fields concatenated, every other field the first
    part's). A SLAM recording has the map at its start, and ends
    each map it holds with it.

    Attributes:
        map (blueye.protocol.types.SlamMap):
            The map, or a part of it.
    """

    map: slam.SlamMap = proto.Field(
        proto.MESSAGE,
        number=1,
        message=slam.SlamMap,
    )


class SlamStatusTel(proto.Message):
    r"""The SLAM's state.

    Published on the SLAM publisher once a second, and when it
    changes.

    Attributes:
        active (bool):
            True while the SLAM is mapping: its sensors
            are on and scans are placed.
        map_id (int):
            Identifier of the current map, 0 when the
            SLAM has no map.
        recording (blueye.protocol.types.SlamRecordingState):
            The recording, when one runs or ran.
        sensors (MutableSequence[blueye.protocol.types.SlamSensorStatus]):
            The sensors that feed the SLAM.
        map_full (bool):
            True if the map holds as many points as it
            may: it is placed in, but grows no more.
        loop_closure (bool):
            True if the SLAM corrects its trajectory with
            loop closures (it has a back end).
        frame (blueye.protocol.types.SlamMapFrame):
            How the current map's frame lies in the world
            (unset before its first scan).
        sequence (int):
            Sequence of the newest update of the current
            map (SlamMapUpdate.sequence), 0 for none: a
            client that has applied less of the current map
            has missed one, and catches up (GetSlamMapReq).
        aiding (blueye.protocol.types.SlamAiding):
            What other than its sensors the estimate
            rests on now.
        backend_failed (bool):
            True if the SLAM's back end failed and was
            dropped: the current map has no more loop
            closures.
        base_map (blueye.protocol.types.SlamBaseMapState):
            The base map and where finding the map in it
            stands; unset when the SLAM cannot localize in
            one. Also published when it changes.
    """

    active: bool = proto.Field(
        proto.BOOL,
        number=1,
    )
    map_id: int = proto.Field(
        proto.UINT32,
        number=2,
    )
    recording: slam.SlamRecordingState = proto.Field(
        proto.MESSAGE,
        number=3,
        message=slam.SlamRecordingState,
    )
    sensors: MutableSequence[slam.SlamSensorStatus] = proto.RepeatedField(
        proto.MESSAGE,
        number=4,
        message=slam.SlamSensorStatus,
    )
    map_full: bool = proto.Field(
        proto.BOOL,
        number=5,
    )
    loop_closure: bool = proto.Field(
        proto.BOOL,
        number=6,
    )
    frame: slam.SlamMapFrame = proto.Field(
        proto.MESSAGE,
        number=7,
        message=slam.SlamMapFrame,
    )
    sequence: int = proto.Field(
        proto.UINT64,
        number=8,
    )
    aiding: slam.SlamAiding = proto.Field(
        proto.MESSAGE,
        number=9,
        message=slam.SlamAiding,
    )
    backend_failed: bool = proto.Field(
        proto.BOOL,
        number=10,
    )
    base_map: slam.SlamBaseMapState = proto.Field(
        proto.MESSAGE,
        number=11,
        message=slam.SlamBaseMapState,
    )


class SlamBaseMapTel(proto.Message):
    r"""The base map the SLAM localizes in (SlamStatusTel.base_map), whole
    or a part of it (SlamMap.part, put together as SlamMapTel's).

    Recorded, not published: a SLAM recording holds it once, when it is
    loaded while recording, or when a recording starts with one loaded,
    so that playing the recording back draws it where the status puts
    it. A client reads the base map from its file
    (SlamBaseMapState.name).

    Attributes:
        load_id (int):
            The load it is (SlamBaseMapState.load_id).
        map (blueye.protocol.types.SlamMap):
            The base map, or a part of it.
    """

    load_id: int = proto.Field(
        proto.UINT32,
        number=1,
    )
    map: slam.SlamMap = proto.Field(
        proto.MESSAGE,
        number=2,
        message=slam.SlamMap,
    )


__all__ = tuple(sorted(__protobuf__.manifest))
