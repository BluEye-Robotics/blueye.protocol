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

from google.protobuf import any_pb2  # type: ignore
from google.protobuf import duration_pb2  # type: ignore
from google.protobuf import timestamp_pb2  # type: ignore


__protobuf__ = proto.module(
    package='blueye.protocol',
    manifest={
        'ManipulatorControlMode',
        'ManipulatorPose',
        'IntervalType',
        'LocationSource',
        'HeadingSource',
        'HeadingMode',
        'ResetCoordinateSource',
        'NotificationType',
        'NotificationLevel',
        'StorageLocation',
        'Model',
        'PressureSensorType',
        'PowerSource',
        'Resolution',
        'Framerate',
        'Camera',
        'StreamingProtocol',
        'RecordingCodec',
        'TemperatureUnit',
        'LogoType',
        'DepthUnit',
        'ThicknessUnit',
        'FontSize',
        'GuestPortDeviceID',
        'GuestPortNumber',
        'GuestPortCapability',
        'NavigationSensorID',
        'GnssFixMode',
        'GnssConstellation',
        'GuestPortDetachStatus',
        'GuestPortError',
        'MultibeamFrequencyMode',
        'ThermalZoneId',
        'AnnotationSource',
        'BinlogRecord',
        'LogEntry',
        'KernelLogEntry',
        'MotionInput',
        'Lights',
        'Laser',
        'Point2D',
        'LaserDetection',
        'LatLongPosition',
        'ConnectionDuration',
        'AutoHeadingState',
        'AutoDepthState',
        'AutoAltitudeState',
        'StationKeepingState',
        'WeatherVaningState',
        'AutoPilotSurgeYawState',
        'AutoPilotHeaveState',
        'SpotlightState',
        'ActiveTrackState',
        'OrbitState',
        'VisionTrackingState',
        'ControlMode',
        'TiltStabilizationState',
        'SystemTime',
        'GripperVelocities',
        'CartesianManipulatorInput',
        'CylindricalManipulatorInput',
        'KnownPoseManipulatorInput',
        'Gripper',
        'ReachHardwareStatus',
        'GripperDeviceDiagnostics',
        'GripperInfo',
        'GripperDiagnostics',
        'ClientInfo',
        'ConnectedClient',
        'RecordState',
        'TimeLapseState',
        'WaterDensity',
        'PingerConfiguration',
        'WaterTemperature',
        'CPUTemperature',
        'CanisterTemperature',
        'CanisterHumidity',
        'PowerCanister',
        'Battery',
        'BatteryBQ40Z50',
        'Attitude',
        'MagneticDeclination',
        'Altitude',
        'ForwardDistance',
        'PositionEstimate',
        'ResetPositionSettings',
        'DvlTransducer',
        'DvlVelocity',
        'Depth',
        'Reference',
        'Notification',
        'ControlForce',
        'ControllerHealth',
        'DiveTime',
        'RecordOn',
        'StorageSpace',
        'StoragePartition',
        'RemovableStorageDevice',
        'RemovableStorageErrorFlags',
        'CalibrationState',
        'IperfStatus',
        'NStreamers',
        'TiltAngle',
        'TiltVelocity',
        'CvModelInfo',
        'CameraCalibration',
        'DroneInfo',
        'ErrorFlags',
        'CameraParameters',
        'OverlayParameters',
        'NavigationSensorStatus',
        'GnssSatellite',
        'GnssStatus',
        'GuestPortDevice',
        'GuestPortDeviceList',
        'GuestPortConnectorInfo',
        'GuestPortInfo',
        'GuestPortRestartInfo',
        'ThicknessGauge',
        'CpProbe',
        'GenericServo',
        'MultibeamServo',
        'GuestPortCurrent',
        'Vector3',
        'Imu',
        'CompassEmi',
        'MedusaSpectrometerData',
        'MultibeamPing',
        'MultibeamConfig',
        'MultibeamDiscovery',
        'MultibeamColorFilter',
        'MultibeamErrorFlags',
        'MultibeamFrameOffset',
        'MutltibeamRecordingIndex',
        'PersistentStorageSettings',
        'CPUInfo',
        'CpuCoreLoad',
        'GpuInfo',
        'DlaInfo',
        'MemoryInfo',
        'ThermalZone',
        'VideoCodecInfo',
        'NvmeInfo',
        'SystemPerformanceInfo',
        'SurfaceUnitBatteryInfo',
        'SurfaceUnitVersionInfo',
        'BoundingBox',
        'SegmentationMask',
        'ObjectDetection',
        'ModelDetections',
        'FilterMessage',
        'MarineSnowFilterFrames',
        'CameraPanTiltZoom',
        'OperatorInfo',
        'SotState',
        'Annotation',
        'Quaternion',
        'PointCloud',
    },
)


class ManipulatorControlMode(proto.Enum):
    r"""How the arm input of the last command was read, as reported
    in telemetry.

    Attributes:
        MANIPULATOR_CONTROL_MODE_UNSPECIFIED (0):
            No arm input.
        MANIPULATOR_CONTROL_MODE_CYLINDRICAL (1):
            CylindricalManipulatorInput.
        MANIPULATOR_CONTROL_MODE_CARTESIAN (2):
            CartesianManipulatorInput.
        MANIPULATOR_CONTROL_MODE_KNOWN_POSE (3):
            KnownPoseManipulatorInput.
    """
    MANIPULATOR_CONTROL_MODE_UNSPECIFIED = 0
    """No arm input."""
    MANIPULATOR_CONTROL_MODE_CYLINDRICAL = 1
    """CylindricalManipulatorInput."""
    MANIPULATOR_CONTROL_MODE_CARTESIAN = 2
    """CartesianManipulatorInput."""
    MANIPULATOR_CONTROL_MODE_KNOWN_POSE = 3
    """KnownPoseManipulatorInput."""


class ManipulatorPose(proto.Enum):
    r"""Named manipulator poses.

    Attributes:
        MANIPULATOR_POSE_UNSPECIFIED (0):
            No pose.
        MANIPULATOR_POSE_STOWED (1):
            Folded for transport, launch and recovery.
        MANIPULATOR_POSE_DEPLOYED (2):
            Unfolded and ready to work.
    """
    MANIPULATOR_POSE_UNSPECIFIED = 0
    """No pose."""
    MANIPULATOR_POSE_STOWED = 1
    """Folded for transport, launch and recovery."""
    MANIPULATOR_POSE_DEPLOYED = 2
    """Unfolded and ready to work."""


class IntervalType(proto.Enum):
    r"""Interval type for time-lapse photos.

    Attributes:
        INTERVAL_TYPE_UNSPECIFIED (0):
            Unspecified.
        INTERVAL_TYPE_TIME (1):
            Time interval.
        INTERVAL_TYPE_DISTANCE (2):
            Distance interval.
    """
    INTERVAL_TYPE_UNSPECIFIED = 0
    """Unspecified."""
    INTERVAL_TYPE_TIME = 1
    """Time interval."""
    INTERVAL_TYPE_DISTANCE = 2
    """Distance interval."""


class LocationSource(proto.Enum):
    r"""Location source used in magnetic declination look-up.

    Attributes:
        LOCATION_SOURCE_UNSPECIFIED (0):
            The position is not set.
        LOCATION_SOURCE_USER (1):
            Typically pilot device GPS.
        LOCATION_SOURCE_DRONE (2):
            Blueye GPS, DVL, or a USBL system.
    """
    LOCATION_SOURCE_UNSPECIFIED = 0
    """The position is not set."""
    LOCATION_SOURCE_USER = 1
    """Typically pilot device GPS."""
    LOCATION_SOURCE_DRONE = 2
    """Blueye GPS, DVL, or a USBL system."""


class HeadingSource(proto.Enum):
    r"""Heading source used during reset of the position estimate.

    Attributes:
        HEADING_SOURCE_UNSPECIFIED (0):
            Unspecified.
        HEADING_SOURCE_DRONE_COMPASS (1):
            Uses the drone magnetic compass to set the
            heading.
        HEADING_SOURCE_MANUAL_INPUT (2):
            Used when the user sets the heading manually.
    """
    HEADING_SOURCE_UNSPECIFIED = 0
    """Unspecified."""
    HEADING_SOURCE_DRONE_COMPASS = 1
    """Uses the drone magnetic compass to set the heading."""
    HEADING_SOURCE_MANUAL_INPUT = 2
    """Used when the user sets the heading manually."""


class HeadingMode(proto.Enum):
    r"""Heading mode used during dead reckoning with a DVL.

    Attributes:
        HEADING_MODE_UNSPECIFIED (0):
            Unspecified.
        HEADING_MODE_MAGNETIC_COMPASS (1):
            Uses the best available magnetic compass
            heading.
        HEADING_MODE_GYRO_ONLY (2):
            Uses the best available gyro based heading.
    """
    HEADING_MODE_UNSPECIFIED = 0
    """Unspecified."""
    HEADING_MODE_MAGNETIC_COMPASS = 1
    """Uses the best available magnetic compass heading."""
    HEADING_MODE_GYRO_ONLY = 2
    """Uses the best available gyro based heading."""


class ResetCoordinateSource(proto.Enum):
    r"""The coordinate source to use when resetting the position
    estimate.

    Attributes:
        RESET_COORDINATE_SOURCE_UNSPECIFIED (0):
            Unspecified, fallback to device GPS
        RESET_COORDINATE_SOURCE_DEVICE_GPS (1):
            Uses the device GPS to set the reset point
        RESET_COORDINATE_SOURCE_MANUAL (2):
            Uses a coordinate in decimal degrees to set
            the reset point
        RESET_COORDINATE_SOURCE_BLUEYE_GNSS (3):
            Uses the Blueye GNSS to set the reset point
    """
    RESET_COORDINATE_SOURCE_UNSPECIFIED = 0
    """Unspecified, fallback to device GPS"""
    RESET_COORDINATE_SOURCE_DEVICE_GPS = 1
    """Uses the device GPS to set the reset point"""
    RESET_COORDINATE_SOURCE_MANUAL = 2
    """Uses a coordinate in decimal degrees to set the reset point"""
    RESET_COORDINATE_SOURCE_BLUEYE_GNSS = 3
    """Uses the Blueye GNSS to set the reset point"""


class NotificationType(proto.Enum):
    r"""Notification is used for displaying info, warnings, and
    errors to the user.

    Attributes:
        NOTIFICATION_TYPE_UNSPECIFIED (0):
            Unspecified.
        NOTIFICATION_TYPE_POSITION_ESTIMATE_IS_INACCURATE (1):
            Position estimate is inaccurate.
        NOTIFICATION_TYPE_DRONE_POSITION_IS_UNKNOWN (2):
            Drone position is unknown.
        NOTIFICATION_TYPE_USER_POSITION_IS_UNKNOWN (3):
            User position is unknown.
        NOTIFICATION_TYPE_NO_MISSION_LOADED (4):
            No mission is loaded.
        NOTIFICATION_TYPE_MISSION_LOADED (5):
            Mission is loaded.
        NOTIFICATION_TYPE_FAILED_TO_LOAD_MISSION (6):
            Failed to load mission.
        NOTIFICATION_TYPE_MISSION_COMPLETE (7):
            Mission is complete.
        NOTIFICATION_TYPE_INSTRUCTION_COMPLETE (8):
            Instruction is complete.
        NOTIFICATION_TYPE_WAYPOINT_REACHED (9):
            Waypoint reached.
        NOTIFICATION_TYPE_DEPTH_TARGET_REACHED (10):
            Depth set point is reached.
        NOTIFICATION_TYPE_ALTITUDE_TARGET_REACHED (11):
            Altitude set point is reached.
        NOTIFICATION_TYPE_WAYPOINT_IS_TOO_FAR_AWAY (12):
            The waypoint is too far away.
        NOTIFICATION_TYPE_DEPTH_SET_POINT_IS_TOO_FAR_AWAY (13):
            The depth set point is too far away.
        NOTIFICATION_TYPE_TIME_TO_COMPLETE_IS_TOO_LONG (14):
            The time to complete the mission is too long.
        NOTIFICATION_TYPE_RETURNING_TO_HOME (15):
            Returning to home.
        NOTIFICATION_TYPE_GO_TO_SURFACE (16):
            Go to surface.
        NOTIFICATION_TYPE_GO_TO_SEABED (17):
            Go to seabed with an altimeter.
        NOTIFICATION_TYPE_GO_TO_WAYPOINT (18):
            Go to waypoint.
        NOTIFICATION_TYPE_GO_TO_DEPTH_SET_POINT (19):
            Go to depth set point.
        NOTIFICATION_TYPE_GO_TO_WAYPOINT_WITH_DEPTH_SET_POINT (20):
            Go to waypoint with depth set point.
        NOTIFICATION_TYPE_MISSION_STARTED (21):
            Mission is started.
        NOTIFICATION_TYPE_MISSION_PAUSED (22):
            Mission is paused.
        NOTIFICATION_TYPE_MISSION_RESUMED (23):
            Mission is resumed.
        NOTIFICATION_TYPE_MISSION_ABORTED (24):
            Mission is aborted.
        NOTIFICATION_TYPE_DRONE_IS_STUCK (25):
            Drone is stuck during a mission.
        NOTIFICATION_TYPE_WAIT_FOR (26):
            Wait for instruction running.
        NOTIFICATION_TYPE_CAMERA_ACTION (27):
            Camera action initiated.
        NOTIFICATION_TYPE_SET_TILT_MAIN_CAMERA (28):
            Set tilt for main camera.
        NOTIFICATION_TYPE_SET_TILT_MULTIBEAM (29):
            Set tilt for multibeam.
        NOTIFICATION_TYPE_INSTRUCTION_SKIPPED (30):
            When an instruction is not available in the
            ROV.
        NOTIFICATION_TYPE_DVL_HIGH_TEMPERATURE_DETECTED (31):
            DVL high temperature detected.
        NOTIFICATION_TYPE_DVL_THERMAL_PROTECTION_MODE_DETECTED (32):
            DVL thermal protection mode detected.
        NOTIFICATION_TYPE_VIDEO_PARTITION_NOT_MOUNTED (33):
            Video partition not mounted.
        NOTIFICATION_TYPE_DVL_PROTOCOL_UNSUPPORTED (34):
            DVL firmware speaks a protocol version Blunux
            does not support.
        NOTIFICATION_TYPE_INSTRUCTION_STARTED (35):
            An instruction started; the value names it or
            is its target.
        NOTIFICATION_TYPE_MISSION_PAUSED_BY_INSTRUCTION (36):
            Paused after the instruction whose id is the
            value.
        NOTIFICATION_TYPE_MISSION_UPDATED (37):
            The loaded mission was changed; the value
            says what changed.
        NOTIFICATION_TYPE_MISSION_RULE_FIRED (38):
            A mission rule fired; the value is its name.
        NOTIFICATION_TYPE_MISSION_RULE_RELEASED (39):
            A mission rule released; the value is its
            name.
        NOTIFICATION_TYPE_MULTIBEAM_SONAR_MISMATCH (40):
            A multibeam instruction was made for a
            different sonar than the one the multibeam
            driver reports; the value is the instruction's
            id. A MultibeamConfigCommand is skipped. An
            ActivateMultibeamCommand still starts or stops
            the driver, but without its configuration.
    """
    NOTIFICATION_TYPE_UNSPECIFIED = 0
    """Unspecified."""
    NOTIFICATION_TYPE_POSITION_ESTIMATE_IS_INACCURATE = 1
    """Position estimate is inaccurate."""
    NOTIFICATION_TYPE_DRONE_POSITION_IS_UNKNOWN = 2
    """Drone position is unknown."""
    NOTIFICATION_TYPE_USER_POSITION_IS_UNKNOWN = 3
    """User position is unknown."""
    NOTIFICATION_TYPE_NO_MISSION_LOADED = 4
    """No mission is loaded."""
    NOTIFICATION_TYPE_MISSION_LOADED = 5
    """Mission is loaded."""
    NOTIFICATION_TYPE_FAILED_TO_LOAD_MISSION = 6
    """Failed to load mission."""
    NOTIFICATION_TYPE_MISSION_COMPLETE = 7
    """Mission is complete."""
    NOTIFICATION_TYPE_INSTRUCTION_COMPLETE = 8
    """Instruction is complete."""
    NOTIFICATION_TYPE_WAYPOINT_REACHED = 9
    """Waypoint reached."""
    NOTIFICATION_TYPE_DEPTH_TARGET_REACHED = 10
    """Depth set point is reached."""
    NOTIFICATION_TYPE_ALTITUDE_TARGET_REACHED = 11
    """Altitude set point is reached."""
    NOTIFICATION_TYPE_WAYPOINT_IS_TOO_FAR_AWAY = 12
    """The waypoint is too far away."""
    NOTIFICATION_TYPE_DEPTH_SET_POINT_IS_TOO_FAR_AWAY = 13
    """The depth set point is too far away."""
    NOTIFICATION_TYPE_TIME_TO_COMPLETE_IS_TOO_LONG = 14
    """The time to complete the mission is too long."""
    NOTIFICATION_TYPE_RETURNING_TO_HOME = 15
    """Returning to home."""
    NOTIFICATION_TYPE_GO_TO_SURFACE = 16
    """Go to surface."""
    NOTIFICATION_TYPE_GO_TO_SEABED = 17
    """Go to seabed with an altimeter."""
    NOTIFICATION_TYPE_GO_TO_WAYPOINT = 18
    """Go to waypoint."""
    NOTIFICATION_TYPE_GO_TO_DEPTH_SET_POINT = 19
    """Go to depth set point."""
    NOTIFICATION_TYPE_GO_TO_WAYPOINT_WITH_DEPTH_SET_POINT = 20
    """Go to waypoint with depth set point."""
    NOTIFICATION_TYPE_MISSION_STARTED = 21
    """Mission is started."""
    NOTIFICATION_TYPE_MISSION_PAUSED = 22
    """Mission is paused."""
    NOTIFICATION_TYPE_MISSION_RESUMED = 23
    """Mission is resumed."""
    NOTIFICATION_TYPE_MISSION_ABORTED = 24
    """Mission is aborted."""
    NOTIFICATION_TYPE_DRONE_IS_STUCK = 25
    """Drone is stuck during a mission."""
    NOTIFICATION_TYPE_WAIT_FOR = 26
    """Wait for instruction running."""
    NOTIFICATION_TYPE_CAMERA_ACTION = 27
    """Camera action initiated."""
    NOTIFICATION_TYPE_SET_TILT_MAIN_CAMERA = 28
    """Set tilt for main camera."""
    NOTIFICATION_TYPE_SET_TILT_MULTIBEAM = 29
    """Set tilt for multibeam."""
    NOTIFICATION_TYPE_INSTRUCTION_SKIPPED = 30
    """When an instruction is not available in the ROV."""
    NOTIFICATION_TYPE_DVL_HIGH_TEMPERATURE_DETECTED = 31
    """DVL high temperature detected."""
    NOTIFICATION_TYPE_DVL_THERMAL_PROTECTION_MODE_DETECTED = 32
    """DVL thermal protection mode detected."""
    NOTIFICATION_TYPE_VIDEO_PARTITION_NOT_MOUNTED = 33
    """Video partition not mounted."""
    NOTIFICATION_TYPE_DVL_PROTOCOL_UNSUPPORTED = 34
    """DVL firmware speaks a protocol version Blunux does not
    support."""
    NOTIFICATION_TYPE_INSTRUCTION_STARTED = 35
    """An instruction started; the value names it or is its target."""
    NOTIFICATION_TYPE_MISSION_PAUSED_BY_INSTRUCTION = 36
    """Paused after the instruction whose id is the value."""
    NOTIFICATION_TYPE_MISSION_UPDATED = 37
    """The loaded mission was changed; the value says what changed."""
    NOTIFICATION_TYPE_MISSION_RULE_FIRED = 38
    """A mission rule fired; the value is its name."""
    NOTIFICATION_TYPE_MISSION_RULE_RELEASED = 39
    """A mission rule released; the value is its name."""
    NOTIFICATION_TYPE_MULTIBEAM_SONAR_MISMATCH = 40
    """A multibeam instruction was made for a different sonar than
    the one the multibeam driver reports; the value is the
    instruction's id. A MultibeamConfigCommand is skipped. An
    ActivateMultibeamCommand still starts or stops the driver, but
    without its configuration."""


class NotificationLevel(proto.Enum):
    r"""List of available notification levels.

    Attributes:
        NOTIFICATION_LEVEL_UNSPECIFIED (0):
            Unspecified.
        NOTIFICATION_LEVEL_INFO (1):
            Information.
        NOTIFICATION_LEVEL_WARNING (2):
            Warning.
        NOTIFICATION_LEVEL_ERROR (3):
            Error.
    """
    NOTIFICATION_LEVEL_UNSPECIFIED = 0
    """Unspecified."""
    NOTIFICATION_LEVEL_INFO = 1
    """Information."""
    NOTIFICATION_LEVEL_WARNING = 2
    """Warning."""
    NOTIFICATION_LEVEL_ERROR = 3
    """Error."""


class StorageLocation(proto.Enum):
    r"""Storage location.

    Used to specify which storage location to use for recording
    photos and videos.

    Attributes:
        STORAGE_LOCATION_UNSPECIFIED (0):
            Unspecified.
        STORAGE_LOCATION_INTERNAL (1):
            Internal storage of the drone.
        STORAGE_LOCATION_REMOVABLE (2):
            Removable storage device.
    """
    STORAGE_LOCATION_UNSPECIFIED = 0
    """Unspecified."""
    STORAGE_LOCATION_INTERNAL = 1
    """Internal storage of the drone."""
    STORAGE_LOCATION_REMOVABLE = 2
    """Removable storage device."""


class Model(proto.Enum):
    r"""Drone models produced by Blueye.

    Attributes:
        MODEL_UNSPECIFIED (0):
            ModelName not specified.
        MODEL_PIONEER (1):
            Blueye Pioneer, the first model.
        MODEL_PRO (2):
            Blueye Pro, features camera tilt.
        MODEL_X1 (4):
            Blueye X1, features camera tilt and one guest
            port.
        MODEL_X3 (3):
            Blueye X3, features support for peripherals.
        MODEL_X3_ULTRA (6):
            Blueye X3 Ultra.
        MODEL_X7 (7):
            Blueye X7.
        MODEL_NEXT (5):
            Blueye ?
    """
    MODEL_UNSPECIFIED = 0
    """ModelName not specified."""
    MODEL_PIONEER = 1
    """Blueye Pioneer, the first model."""
    MODEL_PRO = 2
    """Blueye Pro, features camera tilt."""
    MODEL_X1 = 4
    """Blueye X1, features camera tilt and one guest port."""
    MODEL_X3 = 3
    """Blueye X3, features support for peripherals."""
    MODEL_X3_ULTRA = 6
    """Blueye X3 Ultra."""
    MODEL_X7 = 7
    """Blueye X7."""
    MODEL_NEXT = 5
    """Blueye ?"""


class PressureSensorType(proto.Enum):
    r"""Depth sensors used by the drone.

    Attributes:
        PRESSURE_SENSOR_TYPE_UNSPECIFIED (0):
            Depth sensor type not specified.
        PRESSURE_SENSOR_TYPE_NOT_CONNECTED (1):
            No sensor connected.
        PRESSURE_SENSOR_TYPE_MS5837_30BA26 (2):
            Thh MS5837 30BA26 pressure sensor.
        PRESSURE_SENSOR_TYPE_KELLER_PA7LD (3):
            The extended depth sensor using the Keller
            PA7LD pressure sensor.
        PRESSURE_SENSOR_TYPE_MS5637_02BA03 (4):
            The internal pressure sensor using the MS5637
            02BA03 pressure sensor.
    """
    PRESSURE_SENSOR_TYPE_UNSPECIFIED = 0
    """Depth sensor type not specified."""
    PRESSURE_SENSOR_TYPE_NOT_CONNECTED = 1
    """No sensor connected."""
    PRESSURE_SENSOR_TYPE_MS5837_30BA26 = 2
    """Thh MS5837 30BA26 pressure sensor."""
    PRESSURE_SENSOR_TYPE_KELLER_PA7LD = 3
    """The extended depth sensor using the Keller PA7LD pressure
    sensor."""
    PRESSURE_SENSOR_TYPE_MS5637_02BA03 = 4
    """The internal pressure sensor using the MS5637 02BA03 pressure
    sensor."""


class PowerSource(proto.Enum):
    r"""How the drone is powered.

    Lets clients determine the power configuration (e.g. parallel
    batteries on the X7) directly from DroneInfo, without waiting
    for telemetry. May be extended in the future, e.g. with topside
    power.

    Attributes:
        POWER_SOURCE_UNSPECIFIED (0):
            Power source unknown / not determined.
        POWER_SOURCE_SINGLE_BATTERY (1):
            A single battery.
        POWER_SOURCE_PARALLEL_BATTERIES (2):
            Two batteries running in parallel (e.g. X7).
    """
    POWER_SOURCE_UNSPECIFIED = 0
    """Power source unknown / not determined."""
    POWER_SOURCE_SINGLE_BATTERY = 1
    """A single battery."""
    POWER_SOURCE_PARALLEL_BATTERIES = 2
    """Two batteries running in parallel (e.g. X7)."""


class Resolution(proto.Enum):
    r"""Available camera resolutions.

    Attributes:
        RESOLUTION_UNSPECIFIED (0):
            Resolution not specified.
        RESOLUTION_VGA_480P (4):
            VGA (640x480).
        RESOLUTION_HD_720P (2):
            720p HD (1280x720).
        RESOLUTION_FULLHD_1080P (1):
            1080p Full HD (1920x1080).
        RESOLUTION_UHD_4K (3):
            4K Ultra HD (3840x2160, Only supported on X3
            Ultra).
        RESOLUTION_QHD_2K (5):
            2K QHD (2560x1440, Only supported on X3
            Ultra).
    """
    RESOLUTION_UNSPECIFIED = 0
    """Resolution not specified."""
    RESOLUTION_VGA_480P = 4
    """VGA (640x480)."""
    RESOLUTION_HD_720P = 2
    """720p HD (1280x720)."""
    RESOLUTION_FULLHD_1080P = 1
    """1080p Full HD (1920x1080)."""
    RESOLUTION_UHD_4K = 3
    """4K Ultra HD (3840x2160, Only supported on X3 Ultra)."""
    RESOLUTION_QHD_2K = 5
    """2K QHD (2560x1440, Only supported on X3 Ultra)."""


class Framerate(proto.Enum):
    r"""Available camera frame rates.

    If the requested frame rate is higher than what is supported at
    the current resolution, the frame rate will be reduced while the
    resolution is respected: 60 to 30 and 50 to 25.

    Attributes:
        FRAMERATE_UNSPECIFIED (0):
            Framerate not specified.
        FRAMERATE_FPS_30 (1):
            30 frames per second.
        FRAMERATE_FPS_25 (2):
            25 frames per second.
        FRAMERATE_FPS_60 (3):
            60 frames per second. (Only supported on X3
            Ultra at QHD, 1080p and 720p)
        FRAMERATE_FPS_50 (4):
            50 frames per second. (Only supported on X3
            Ultra at QHD, 1080p and 720p)
    """
    FRAMERATE_UNSPECIFIED = 0
    """Framerate not specified."""
    FRAMERATE_FPS_30 = 1
    """30 frames per second."""
    FRAMERATE_FPS_25 = 2
    """25 frames per second."""
    FRAMERATE_FPS_60 = 3
    """60 frames per second. (Only supported on X3 Ultra at QHD,
    1080p and 720p)"""
    FRAMERATE_FPS_50 = 4
    """50 frames per second. (Only supported on X3 Ultra at QHD,
    1080p and 720p)"""


class Camera(proto.Enum):
    r"""Which camera to control.

    Attributes:
        CAMERA_UNSPECIFIED (0):
            Camera not specified.
        CAMERA_MAIN (1):
            Main camera.
        CAMERA_GUESTPORT (2):
            Guest port camera.
    """
    CAMERA_UNSPECIFIED = 0
    """Camera not specified."""
    CAMERA_MAIN = 1
    """Main camera."""
    CAMERA_GUESTPORT = 2
    """Guest port camera."""


class StreamingProtocol(proto.Enum):
    r"""

    Attributes:
        STREAMING_PROTOCOL_UNSPECIFIED (0):
            Streaming protocol not specified.
        STREAMING_PROTOCOL_RTSP_H264 (1):
            RTSP streaming protocol using H264 codec.
        STREAMING_PROTOCOL_RTSP_MJPEG (2):
            RTSP streaming protocol using MJPEG codec. No
            recording when activated.
    """
    STREAMING_PROTOCOL_UNSPECIFIED = 0
    """Streaming protocol not specified."""
    STREAMING_PROTOCOL_RTSP_H264 = 1
    """RTSP streaming protocol using H264 codec."""
    STREAMING_PROTOCOL_RTSP_MJPEG = 2
    """RTSP streaming protocol using MJPEG codec. No recording when
    activated."""


class RecordingCodec(proto.Enum):
    r"""Recording video codec.

    Attributes:
        RECORDING_CODEC_UNSPECIFIED (0):
            Use platform default (H.264).
        RECORDING_CODEC_H264 (1):
            H.264/AVC codec. Wider compatibility with
            players/editors.
        RECORDING_CODEC_H265 (2):
            H.265/HEVC codec. Better compression, limited
            compatibility. Ultra only.
    """
    RECORDING_CODEC_UNSPECIFIED = 0
    """Use platform default (H.264)."""
    RECORDING_CODEC_H264 = 1
    """H.264/AVC codec. Wider compatibility with players/editors."""
    RECORDING_CODEC_H265 = 2
    """H.265/HEVC codec. Better compression, limited compatibility.
    Ultra only."""


class TemperatureUnit(proto.Enum):
    r"""Available temperature units.

    Attributes:
        TEMPERATURE_UNIT_UNSPECIFIED (0):
            Temperature unit not specified.
        TEMPERATURE_UNIT_CELSIUS (1):
            Temperature should be displayed as Celsius.
        TEMPERATURE_UNIT_FAHRENHEIT (2):
            Temperature should be displayed as
            Fahrenheit.
    """
    TEMPERATURE_UNIT_UNSPECIFIED = 0
    """Temperature unit not specified."""
    TEMPERATURE_UNIT_CELSIUS = 1
    """Temperature should be displayed as Celsius."""
    TEMPERATURE_UNIT_FAHRENHEIT = 2
    """Temperature should be displayed as Fahrenheit."""


class LogoType(proto.Enum):
    r"""Available logo types.

    Attributes:
        LOGO_TYPE_UNSPECIFIED (0):
            Logo type not specified
        LOGO_TYPE_NONE (1):
            Do not add any logo.
        LOGO_TYPE_DEFAULT (2):
            Add default logo.
        LOGO_TYPE_CUSTOM (3):
            Add user defined logo.
    """
    LOGO_TYPE_UNSPECIFIED = 0
    """Logo type not specified"""
    LOGO_TYPE_NONE = 1
    """Do not add any logo."""
    LOGO_TYPE_DEFAULT = 2
    """Add default logo."""
    LOGO_TYPE_CUSTOM = 3
    """Add user defined logo."""


class DepthUnit(proto.Enum):
    r"""Available depth units.

    Attributes:
        DEPTH_UNIT_UNSPECIFIED (0):
            Depth unit not specified.
        DEPTH_UNIT_METERS (1):
            Depth should be displayed as meters.
        DEPTH_UNIT_FEET (2):
            Depth should be displayed as feet.
    """
    DEPTH_UNIT_UNSPECIFIED = 0
    """Depth unit not specified."""
    DEPTH_UNIT_METERS = 1
    """Depth should be displayed as meters."""
    DEPTH_UNIT_FEET = 2
    """Depth should be displayed as feet."""


class ThicknessUnit(proto.Enum):
    r"""Available thickness units.

    Attributes:
        THICKNESS_UNIT_UNSPECIFIED (0):
            Thickness unit not specified.
        THICKNESS_UNIT_MILLIMETERS (1):
            Thickness should be displayed as millimeters.
        THICKNESS_UNIT_INCHES (2):
            Thickness should be displayed as inches.
    """
    THICKNESS_UNIT_UNSPECIFIED = 0
    """Thickness unit not specified."""
    THICKNESS_UNIT_MILLIMETERS = 1
    """Thickness should be displayed as millimeters."""
    THICKNESS_UNIT_INCHES = 2
    """Thickness should be displayed as inches."""


class FontSize(proto.Enum):
    r"""Available font sizes for overlay text elements.

    Attributes:
        FONT_SIZE_UNSPECIFIED (0):
            Font size and margins derived from the
            recording resolution (Blunux >= 5.2). Older
            firmware defaults to 25px.
        FONT_SIZE_PX15 (1):
            15 px.
        FONT_SIZE_PX20 (2):
            20 px.
        FONT_SIZE_PX25 (3):
            25 px.
        FONT_SIZE_PX30 (4):
            30 px.
        FONT_SIZE_PX35 (5):
            35 px.
        FONT_SIZE_PX40 (6):
            40 px.
        FONT_SIZE_PX50 (7):
            50 px.
    """
    FONT_SIZE_UNSPECIFIED = 0
    """Font size and margins derived from the recording resolution
    (Blunux >= 5.2). Older firmware defaults to 25px."""
    FONT_SIZE_PX15 = 1
    """15 px."""
    FONT_SIZE_PX20 = 2
    """20 px."""
    FONT_SIZE_PX25 = 3
    """25 px."""
    FONT_SIZE_PX30 = 4
    """30 px."""
    FONT_SIZE_PX35 = 5
    """35 px."""
    FONT_SIZE_PX40 = 6
    """40 px."""
    FONT_SIZE_PX50 = 7
    """50 px."""


class GuestPortDeviceID(proto.Enum):
    r"""Complete set of supported guest port devices.

    Attributes:
        GUEST_PORT_DEVICE_ID_UNSPECIFIED (0):
            Unspecified.
        GUEST_PORT_DEVICE_ID_BLIND_PLUG (1):
            Blueye Blind Plug.
        GUEST_PORT_DEVICE_ID_TEST_STATION (2):
            Blueye Test Station.
        GUEST_PORT_DEVICE_ID_DEBUG_SERIAL (3):
            Blueye Debug Serial.
        GUEST_PORT_DEVICE_ID_BLUEYE_LIGHT (4):
            Blueye Light.
        GUEST_PORT_DEVICE_ID_BLUEYE_CAM (5):
            Blueye Camera.
        GUEST_PORT_DEVICE_ID_BLUE_ROBOTICS_LUMEN (6):
            Blue Robotics Lumen.
        GUEST_PORT_DEVICE_ID_BLUE_ROBOTICS_NEWTON (7):
            Blue Robotics Newton.
        GUEST_PORT_DEVICE_ID_BLUE_ROBOTICS_PING_SONAR (8):
            Blue Robotics Ping Sonar.
        GUEST_PORT_DEVICE_ID_BLUEPRINT_LAB_REACH_ALPHA (9):
            Blueprint Lab Reach Alpha.
        GUEST_PORT_DEVICE_ID_WATERLINKED_DVL_A50 (10):
            Waterlinked DVL A50.
        GUEST_PORT_DEVICE_ID_IMPACT_SUBSEA_ISS360 (11):
            Impact Subsea ISS360 Sonar.
        GUEST_PORT_DEVICE_ID_BLUEPRINT_SUBSEA_SEATRAC_X010 (12):
            Blueprint Subsea Seatrac X110.
        GUEST_PORT_DEVICE_ID_BLUEPRINT_SUBSEA_OCULUS_M750D (13):
            Blueprint Subsea Oculus M750d.
        GUEST_PORT_DEVICE_ID_CYGNUS_MINI_ROV_THICKNESS_GAUGE (14):
            Cygnus Mini ROV Thickness Gauge.
        GUEST_PORT_DEVICE_ID_BLUE_ROBOTICS_PING360_SONAR (15):
            Blue Robotics Ping360 Scanning Imaging Sonar.
        GUEST_PORT_DEVICE_ID_TRITECH_GEMINI_720IM (16):
            Tritech Gemini 720im Multibeam Sonar.
        GUEST_PORT_DEVICE_ID_BLUEYE_LIGHT_PAIR (17):
            Blueye Light Pair.
        GUEST_PORT_DEVICE_ID_TRITECH_GEMINI_MICRON (18):
            Tritech Micron Gemini.
        GUEST_PORT_DEVICE_ID_OCEAN_TOOLS_DIGICP (19):
            Ocean Tools DigiCP.
        GUEST_PORT_DEVICE_ID_TRITECH_GEMINI_720IK (20):
            Tritech Gemini 720ik Multibeam Sonar.
        GUEST_PORT_DEVICE_ID_NORTEK_NUCLEUS_1000 (21):
            Nortek Nucleus 1000 DVL.
        GUEST_PORT_DEVICE_ID_BLUEYE_GENERIC_SERVO (22):
            Blueye Generic Servo.
        GUEST_PORT_DEVICE_ID_BLUEYE_MULTIBEAM_SERVO (23):
            Blueye Multibeam Skid Servo.
        GUEST_PORT_DEVICE_ID_BLUE_ROBOTICS_DETACHABLE_NEWTON (24):
            Detachable Blue Robotics Newton.
        GUEST_PORT_DEVICE_ID_INSITU_AQUA_TROLL_500 (25):
            In-Situ Aqua TROLL 500.
        GUEST_PORT_DEVICE_ID_MEDUSA_RADIOMETRICS_MS100 (26):
            Medusa Radiometrics Gamma Ray Sensor.
        GUEST_PORT_DEVICE_ID_LASER_TOOLS_SEA_BEAM (27):
            Laser Tools Sea Beam Underwater Laser.
        GUEST_PORT_DEVICE_ID_SPOT_X_LASER_SCALERS (28):
            Spot X Laser Scalers.
        GUEST_PORT_DEVICE_ID_BLUEPRINT_SUBSEA_OCULUS_M1200D (29):
            Blueprint Subsea Oculus M1200d.
        GUEST_PORT_DEVICE_ID_BLUEPRINT_SUBSEA_OCULUS_M3000D (30):
            Blueprint Subsea Oculus M3000d.
        GUEST_PORT_DEVICE_ID_INSITU_AQUA_TROLL_100 (31):
            In-Situ Aqua TROLL 100.
        GUEST_PORT_DEVICE_ID_INSITU_RDO_PRO_X (32):
            In-Situ RDO PRO-X.
        GUEST_PORT_DEVICE_ID_INSITU_RDO_BLUE (33):
            In-Situ RDO Blue.
        GUEST_PORT_DEVICE_ID_BLUEYE_CAMERA_SERVO (34):
            Blueye Camera Servo.
        GUEST_PORT_DEVICE_ID_BLUEYE_MULTIBEAM_HEAD_SERVO (35):
            Blueye Multibeam Head Servo.
        GUEST_PORT_DEVICE_ID_CERULEAN_OMNISCAN_450FS (36):
            Cerulean Omniscan 450 FS.
        GUEST_PORT_DEVICE_ID_CERULEAN_OMNISCAN_450SS (37):
            Cerulean Omniscan 450 SS.
        GUEST_PORT_DEVICE_ID_BLUEYE_GNSS_DEVICE (38):
            Blueye GNSS device.
        GUEST_PORT_DEVICE_ID_WATERLINKED_DVL_A50_600 (39):
            Waterlinked DVL A50 600m.
        GUEST_PORT_DEVICE_ID_IMAGENEX_831L (40):
            Imagenex 831L Pipe Profiling Sonar.
        GUEST_PORT_DEVICE_ID_BLUEPRINT_SUBSEA_OCULUS_C550D (41):
            Blueprint Subsea Oculus C550d.
        GUEST_PORT_DEVICE_ID_BLUEPRINT_SUBSEA_OCULUS_M370S (42):
            Blueprint Subsea Oculus M370s.
        GUEST_PORT_DEVICE_ID_WATERLINKED_SONAR_3D15 (43):
            Waterlinked Sonar 3D-15.
        GUEST_PORT_DEVICE_ID_CERULEAN_TRACKER_650 (44):
            Cerulean Tracker 650.
        GUEST_PORT_DEVICE_ID_BLUEYE_EXTERNAL_USB_STORAGE (45):
            Blueye External USB Storage.
        GUEST_PORT_DEVICE_ID_BLUEYE_MULTIBEAM_SERVO_V2 (46):
            Blueye Multibeam Skid Servo V2.
        GUEST_PORT_DEVICE_ID_CERULEAN_OMNISCAN_450_COMPACT (47):
            Cerulean Omniscan 450 Compact.
        GUEST_PORT_DEVICE_ID_BLUEYE_SCALING_LASER (48):
            Blueye Scaling Laser.
        GUEST_PORT_DEVICE_ID_CYGNUS_MINI_ROV_THICKNESS_GAUGE_RS232 (49):
            Cygnus Mini ROV Thickness Gauge on a
            connector that converts its RS485 to RS232,
            letting it be used on drones with no RS485, such
            as the X7.
        GUEST_PORT_DEVICE_ID_WATERLINKED_DVL_A100 (50):
            Waterlinked DVL A100.
        GUEST_PORT_DEVICE_ID_OUTLAND_TECHNOLOGY_MP200 (51):
            Outland Technology MP-200 Manipulator.
        GUEST_PORT_DEVICE_ID_REACH_ROBOTICS_REACH_ALPHA_5 (52):
            Reach Robotics Reach Alpha 5 Manipulator.
        GUEST_PORT_DEVICE_ID_BLUEYE_MULTIBEAM_SERVO_V3 (53):
            Blueye Multibeam Skid Servo V3.
        GUEST_PORT_DEVICE_ID_BLUE_ROBOTICS_DETACHABLE_NEWTON_V2 (54):
            Detachable Blue Robotics Newton V2.
        GUEST_PORT_DEVICE_ID_BLUEYE_SCALING_LASER_V2 (55):
            Blueye Scaling Laser V2.
    """
    GUEST_PORT_DEVICE_ID_UNSPECIFIED = 0
    """Unspecified."""
    GUEST_PORT_DEVICE_ID_BLIND_PLUG = 1
    """Blueye Blind Plug."""
    GUEST_PORT_DEVICE_ID_TEST_STATION = 2
    """Blueye Test Station."""
    GUEST_PORT_DEVICE_ID_DEBUG_SERIAL = 3
    """Blueye Debug Serial."""
    GUEST_PORT_DEVICE_ID_BLUEYE_LIGHT = 4
    """Blueye Light."""
    GUEST_PORT_DEVICE_ID_BLUEYE_CAM = 5
    """Blueye Camera."""
    GUEST_PORT_DEVICE_ID_BLUE_ROBOTICS_LUMEN = 6
    """Blue Robotics Lumen."""
    GUEST_PORT_DEVICE_ID_BLUE_ROBOTICS_NEWTON = 7
    """Blue Robotics Newton."""
    GUEST_PORT_DEVICE_ID_BLUE_ROBOTICS_PING_SONAR = 8
    """Blue Robotics Ping Sonar."""
    GUEST_PORT_DEVICE_ID_BLUEPRINT_LAB_REACH_ALPHA = 9
    """Blueprint Lab Reach Alpha."""
    GUEST_PORT_DEVICE_ID_WATERLINKED_DVL_A50 = 10
    """Waterlinked DVL A50."""
    GUEST_PORT_DEVICE_ID_IMPACT_SUBSEA_ISS360 = 11
    """Impact Subsea ISS360 Sonar."""
    GUEST_PORT_DEVICE_ID_BLUEPRINT_SUBSEA_SEATRAC_X010 = 12
    """Blueprint Subsea Seatrac X110."""
    GUEST_PORT_DEVICE_ID_BLUEPRINT_SUBSEA_OCULUS_M750D = 13
    """Blueprint Subsea Oculus M750d."""
    GUEST_PORT_DEVICE_ID_CYGNUS_MINI_ROV_THICKNESS_GAUGE = 14
    """Cygnus Mini ROV Thickness Gauge."""
    GUEST_PORT_DEVICE_ID_BLUE_ROBOTICS_PING360_SONAR = 15
    """Blue Robotics Ping360 Scanning Imaging Sonar."""
    GUEST_PORT_DEVICE_ID_TRITECH_GEMINI_720IM = 16
    """Tritech Gemini 720im Multibeam Sonar."""
    GUEST_PORT_DEVICE_ID_BLUEYE_LIGHT_PAIR = 17
    """Blueye Light Pair."""
    GUEST_PORT_DEVICE_ID_TRITECH_GEMINI_MICRON = 18
    """Tritech Micron Gemini."""
    GUEST_PORT_DEVICE_ID_OCEAN_TOOLS_DIGICP = 19
    """Ocean Tools DigiCP."""
    GUEST_PORT_DEVICE_ID_TRITECH_GEMINI_720IK = 20
    """Tritech Gemini 720ik Multibeam Sonar."""
    GUEST_PORT_DEVICE_ID_NORTEK_NUCLEUS_1000 = 21
    """Nortek Nucleus 1000 DVL."""
    GUEST_PORT_DEVICE_ID_BLUEYE_GENERIC_SERVO = 22
    """Blueye Generic Servo."""
    GUEST_PORT_DEVICE_ID_BLUEYE_MULTIBEAM_SERVO = 23
    """Blueye Multibeam Skid Servo."""
    GUEST_PORT_DEVICE_ID_BLUE_ROBOTICS_DETACHABLE_NEWTON = 24
    """Detachable Blue Robotics Newton."""
    GUEST_PORT_DEVICE_ID_INSITU_AQUA_TROLL_500 = 25
    """In-Situ Aqua TROLL 500."""
    GUEST_PORT_DEVICE_ID_MEDUSA_RADIOMETRICS_MS100 = 26
    """Medusa Radiometrics Gamma Ray Sensor."""
    GUEST_PORT_DEVICE_ID_LASER_TOOLS_SEA_BEAM = 27
    """Laser Tools Sea Beam Underwater Laser."""
    GUEST_PORT_DEVICE_ID_SPOT_X_LASER_SCALERS = 28
    """Spot X Laser Scalers."""
    GUEST_PORT_DEVICE_ID_BLUEPRINT_SUBSEA_OCULUS_M1200D = 29
    """Blueprint Subsea Oculus M1200d."""
    GUEST_PORT_DEVICE_ID_BLUEPRINT_SUBSEA_OCULUS_M3000D = 30
    """Blueprint Subsea Oculus M3000d."""
    GUEST_PORT_DEVICE_ID_INSITU_AQUA_TROLL_100 = 31
    """In-Situ Aqua TROLL 100."""
    GUEST_PORT_DEVICE_ID_INSITU_RDO_PRO_X = 32
    """In-Situ RDO PRO-X."""
    GUEST_PORT_DEVICE_ID_INSITU_RDO_BLUE = 33
    """In-Situ RDO Blue."""
    GUEST_PORT_DEVICE_ID_BLUEYE_CAMERA_SERVO = 34
    """Blueye Camera Servo."""
    GUEST_PORT_DEVICE_ID_BLUEYE_MULTIBEAM_HEAD_SERVO = 35
    """Blueye Multibeam Head Servo."""
    GUEST_PORT_DEVICE_ID_CERULEAN_OMNISCAN_450FS = 36
    """Cerulean Omniscan 450 FS."""
    GUEST_PORT_DEVICE_ID_CERULEAN_OMNISCAN_450SS = 37
    """Cerulean Omniscan 450 SS."""
    GUEST_PORT_DEVICE_ID_BLUEYE_GNSS_DEVICE = 38
    """Blueye GNSS device."""
    GUEST_PORT_DEVICE_ID_WATERLINKED_DVL_A50_600 = 39
    """Waterlinked DVL A50 600m."""
    GUEST_PORT_DEVICE_ID_IMAGENEX_831L = 40
    """Imagenex 831L Pipe Profiling Sonar."""
    GUEST_PORT_DEVICE_ID_BLUEPRINT_SUBSEA_OCULUS_C550D = 41
    """Blueprint Subsea Oculus C550d."""
    GUEST_PORT_DEVICE_ID_BLUEPRINT_SUBSEA_OCULUS_M370S = 42
    """Blueprint Subsea Oculus M370s."""
    GUEST_PORT_DEVICE_ID_WATERLINKED_SONAR_3D15 = 43
    """Waterlinked Sonar 3D-15."""
    GUEST_PORT_DEVICE_ID_CERULEAN_TRACKER_650 = 44
    """Cerulean Tracker 650."""
    GUEST_PORT_DEVICE_ID_BLUEYE_EXTERNAL_USB_STORAGE = 45
    """Blueye External USB Storage."""
    GUEST_PORT_DEVICE_ID_BLUEYE_MULTIBEAM_SERVO_V2 = 46
    """Blueye Multibeam Skid Servo V2."""
    GUEST_PORT_DEVICE_ID_CERULEAN_OMNISCAN_450_COMPACT = 47
    """Cerulean Omniscan 450 Compact."""
    GUEST_PORT_DEVICE_ID_BLUEYE_SCALING_LASER = 48
    """Blueye Scaling Laser."""
    GUEST_PORT_DEVICE_ID_CYGNUS_MINI_ROV_THICKNESS_GAUGE_RS232 = 49
    """Cygnus Mini ROV Thickness Gauge on a connector that converts
    its RS485 to RS232, letting it be used on drones with no RS485,
    such as the X7."""
    GUEST_PORT_DEVICE_ID_WATERLINKED_DVL_A100 = 50
    """Waterlinked DVL A100."""
    GUEST_PORT_DEVICE_ID_OUTLAND_TECHNOLOGY_MP200 = 51
    """Outland Technology MP-200 Manipulator."""
    GUEST_PORT_DEVICE_ID_REACH_ROBOTICS_REACH_ALPHA_5 = 52
    """Reach Robotics Reach Alpha 5 Manipulator."""
    GUEST_PORT_DEVICE_ID_BLUEYE_MULTIBEAM_SERVO_V3 = 53
    """Blueye Multibeam Skid Servo V3."""
    GUEST_PORT_DEVICE_ID_BLUE_ROBOTICS_DETACHABLE_NEWTON_V2 = 54
    """Detachable Blue Robotics Newton V2."""
    GUEST_PORT_DEVICE_ID_BLUEYE_SCALING_LASER_V2 = 55
    """Blueye Scaling Laser V2."""


class GuestPortNumber(proto.Enum):
    r"""Guest port number.

    Attributes:
        GUEST_PORT_NUMBER_UNSPECIFIED (0):
            Unspecified.
        GUEST_PORT_NUMBER_PORT_1 (1):
            Guest port 1.
        GUEST_PORT_NUMBER_PORT_2 (2):
            Guest port 2.
        GUEST_PORT_NUMBER_PORT_3 (3):
            Guest port 3.
        GUEST_PORT_NUMBER_PORT_4 (4):
            Guest port 4.
        GUEST_PORT_NUMBER_PORT_5 (5):
            Guest port 5.
        GUEST_PORT_NUMBER_PORT_6 (6):
            Guest port 6.
    """
    GUEST_PORT_NUMBER_UNSPECIFIED = 0
    """Unspecified."""
    GUEST_PORT_NUMBER_PORT_1 = 1
    """Guest port 1."""
    GUEST_PORT_NUMBER_PORT_2 = 2
    """Guest port 2."""
    GUEST_PORT_NUMBER_PORT_3 = 3
    """Guest port 3."""
    GUEST_PORT_NUMBER_PORT_4 = 4
    """Guest port 4."""
    GUEST_PORT_NUMBER_PORT_5 = 5
    """Guest port 5."""
    GUEST_PORT_NUMBER_PORT_6 = 6
    """Guest port 6."""


class GuestPortCapability(proto.Enum):
    r"""Physical interfaces a guest port can provide.

    Used both for the interfaces a port provides and for the
    interfaces a device requires from the port it is connected to.

    Attributes:
        GUEST_PORT_CAPABILITY_UNSPECIFIED (0):
            Unspecified.
        GUEST_PORT_CAPABILITY_ETHERNET (1):
            Ethernet.
        GUEST_PORT_CAPABILITY_I2C (2):
            I2C.
        GUEST_PORT_CAPABILITY_RS232 (3):
            RS232 serial.
        GUEST_PORT_CAPABILITY_RS485 (4):
            RS485 serial.
        GUEST_PORT_CAPABILITY_USB2 (5):
            USB 2.0.
        GUEST_PORT_CAPABILITY_PWM (6):
            PWM.
        GUEST_PORT_CAPABILITY_ETHERNET_1G (7):
            Gigabit Ethernet.
        GUEST_PORT_CAPABILITY_I2C_IO (8):
            TCA9536 I/O expander.
        GUEST_PORT_CAPABILITY_I2C_IO_V2 (9):
            PCA9554A I/O expander.
    """
    GUEST_PORT_CAPABILITY_UNSPECIFIED = 0
    """Unspecified."""
    GUEST_PORT_CAPABILITY_ETHERNET = 1
    """Ethernet."""
    GUEST_PORT_CAPABILITY_I2C = 2
    """I2C."""
    GUEST_PORT_CAPABILITY_RS232 = 3
    """RS232 serial."""
    GUEST_PORT_CAPABILITY_RS485 = 4
    """RS485 serial."""
    GUEST_PORT_CAPABILITY_USB2 = 5
    """USB 2.0."""
    GUEST_PORT_CAPABILITY_PWM = 6
    """PWM."""
    GUEST_PORT_CAPABILITY_ETHERNET_1G = 7
    """Gigabit Ethernet."""
    GUEST_PORT_CAPABILITY_I2C_IO = 8
    """TCA9536 I/O expander."""
    GUEST_PORT_CAPABILITY_I2C_IO_V2 = 9
    """PCA9554A I/O expander."""


class NavigationSensorID(proto.Enum):
    r"""List of navigation sensors that can be used by the position
    observer.

    Attributes:
        NAVIGATION_SENSOR_ID_UNSPECIFIED (0):
            Unspecified.
        NAVIGATION_SENSOR_ID_WATERLINKED_DVL_A50 (1):
            Water Linked DVL A50.
        NAVIGATION_SENSOR_ID_WATERLINKED_UGPS_G2 (2):
            Water Linked UGPS G2.
        NAVIGATION_SENSOR_ID_NMEA (3):
            NMEA stream from external positioning system.
        NAVIGATION_SENSOR_ID_BLUEYE_GNSS (4):
            Blueye GNSS device on the ROV.
        NAVIGATION_SENSOR_ID_NORTEK_DVL_NUCLEUS (5):
            Nortek DVL Nucleus 1000.
        NAVIGATION_SENSOR_ID_CERULEAN_TRACKER_650 (6):
            Cerulean Tracker 650.
        NAVIGATION_SENSOR_ID_WATERLINKED_DVL_A100 (7):
            Water Linked DVL A100.
    """
    NAVIGATION_SENSOR_ID_UNSPECIFIED = 0
    """Unspecified."""
    NAVIGATION_SENSOR_ID_WATERLINKED_DVL_A50 = 1
    """Water Linked DVL A50."""
    NAVIGATION_SENSOR_ID_WATERLINKED_UGPS_G2 = 2
    """Water Linked UGPS G2."""
    NAVIGATION_SENSOR_ID_NMEA = 3
    """NMEA stream from external positioning system."""
    NAVIGATION_SENSOR_ID_BLUEYE_GNSS = 4
    """Blueye GNSS device on the ROV."""
    NAVIGATION_SENSOR_ID_NORTEK_DVL_NUCLEUS = 5
    """Nortek DVL Nucleus 1000."""
    NAVIGATION_SENSOR_ID_CERULEAN_TRACKER_650 = 6
    """Cerulean Tracker 650."""
    NAVIGATION_SENSOR_ID_WATERLINKED_DVL_A100 = 7
    """Water Linked DVL A100."""


class GnssFixMode(proto.Enum):
    r"""Position fix mode reported by the NMEA GSA sentence.

    Attributes:
        GNSS_FIX_MODE_UNSPECIFIED (0):
            No GSA sentence has been received.
        GNSS_FIX_MODE_NO_FIX (1):
            The receiver has no position fix.
        GNSS_FIX_MODE_2D (2):
            Horizontal fix only, no usable altitude.
        GNSS_FIX_MODE_3D (3):
            Full three dimensional fix.
    """
    GNSS_FIX_MODE_UNSPECIFIED = 0
    """No GSA sentence has been received."""
    GNSS_FIX_MODE_NO_FIX = 1
    """The receiver has no position fix."""
    GNSS_FIX_MODE_2D = 2
    """Horizontal fix only, no usable altitude."""
    GNSS_FIX_MODE_3D = 3
    """Full three dimensional fix."""


class GnssConstellation(proto.Enum):
    r"""GNSS constellation a satellite belongs to.

    Attributes:
        GNSS_CONSTELLATION_UNSPECIFIED (0):
            Unspecified.
        GNSS_CONSTELLATION_GPS (1):
            GPS.
        GNSS_CONSTELLATION_GLONASS (2):
            GLONASS.
        GNSS_CONSTELLATION_GALILEO (3):
            Galileo.
        GNSS_CONSTELLATION_BEIDOU (4):
            BeiDou.
    """
    GNSS_CONSTELLATION_UNSPECIFIED = 0
    """Unspecified."""
    GNSS_CONSTELLATION_GPS = 1
    """GPS."""
    GNSS_CONSTELLATION_GLONASS = 2
    """GLONASS."""
    GNSS_CONSTELLATION_GALILEO = 3
    """Galileo."""
    GNSS_CONSTELLATION_BEIDOU = 4
    """BeiDou."""


class GuestPortDetachStatus(proto.Enum):
    r"""Status for guest port devices that can be attached and
    detached.

    Attributes:
        GUEST_PORT_DETACH_STATUS_UNSPECIFIED (0):
            Unspecified (Default for non-detachable
            devices).
        GUEST_PORT_DETACH_STATUS_ATTACHED (1):
            Detachable device attached.
        GUEST_PORT_DETACH_STATUS_DETACHED (2):
            Detachable device detached.
    """
    GUEST_PORT_DETACH_STATUS_UNSPECIFIED = 0
    """Unspecified (Default for non-detachable devices)."""
    GUEST_PORT_DETACH_STATUS_ATTACHED = 1
    """Detachable device attached."""
    GUEST_PORT_DETACH_STATUS_DETACHED = 2
    """Detachable device detached."""


class GuestPortError(proto.Enum):
    r"""GuestPort error types.

    Only indicated errors on the guest port connector itself.

    Attributes:
        GUEST_PORT_ERROR_UNSPECIFIED (0):
            Unspecified value.
        GUEST_PORT_ERROR_NOT_CONNECTED (1):
            Device not connected.
        GUEST_PORT_ERROR_READ_ERROR (2):
            EEPROM read error.
        GUEST_PORT_ERROR_NOT_FLASHED (3):
            Connector not flashed.
        GUEST_PORT_ERROR_CRC_ERROR (4):
            Wrong CRC for protobuf message.
        GUEST_PORT_ERROR_PARSE_ERROR (5):
            Protobuf message cannot be parsed.
    """
    GUEST_PORT_ERROR_UNSPECIFIED = 0
    """Unspecified value."""
    GUEST_PORT_ERROR_NOT_CONNECTED = 1
    """Device not connected."""
    GUEST_PORT_ERROR_READ_ERROR = 2
    """EEPROM read error."""
    GUEST_PORT_ERROR_NOT_FLASHED = 3
    """Connector not flashed."""
    GUEST_PORT_ERROR_CRC_ERROR = 4
    """Wrong CRC for protobuf message."""
    GUEST_PORT_ERROR_PARSE_ERROR = 5
    """Protobuf message cannot be parsed."""


class MultibeamFrequencyMode(proto.Enum):
    r"""The frequency mode to use for multibeam devices with dual
    frequency.

    Attributes:
        MULTIBEAM_FREQUENCY_MODE_UNSPECIFIED (0):
            No description available.
        MULTIBEAM_FREQUENCY_MODE_AUTO (1):
            Auto switching mode (if available).
        MULTIBEAM_FREQUENCY_MODE_LOW_FREQUENCY (2):
            Low frequency mode (wide aperture,
            navigation).
        MULTIBEAM_FREQUENCY_MODE_HIGH_FREQUENCY (3):
            High frequency mode (narrow aperture, target
            identification).
    """
    MULTIBEAM_FREQUENCY_MODE_UNSPECIFIED = 0
    MULTIBEAM_FREQUENCY_MODE_AUTO = 1
    """Auto switching mode (if available)."""
    MULTIBEAM_FREQUENCY_MODE_LOW_FREQUENCY = 2
    """Low frequency mode (wide aperture, navigation)."""
    MULTIBEAM_FREQUENCY_MODE_HIGH_FREQUENCY = 3
    """High frequency mode (narrow aperture, target identification)."""


class ThermalZoneId(proto.Enum):
    r"""Thermal zone identifiers.

    Attributes:
        THERMAL_ZONE_ID_UNSPECIFIED (0):
            Unspecified thermal zone.
        THERMAL_ZONE_ID_TJ (1):
            Junction temperature (Tj).
        THERMAL_ZONE_ID_CANISTER (2):
            Canister temperature.
        THERMAL_ZONE_ID_CPU (3):
            CPU thermal zone.
        THERMAL_ZONE_ID_GPU (4):
            GPU thermal zone.
        THERMAL_ZONE_ID_CV0 (5):
            Vision accelerator 0 thermal zone.
        THERMAL_ZONE_ID_CV1 (6):
            Vision accelerator 1 thermal zone.
        THERMAL_ZONE_ID_CV2 (7):
            Vision accelerator 2 thermal zone.
        THERMAL_ZONE_ID_SOC0 (8):
            SoC 0 thermal zone.
        THERMAL_ZONE_ID_SOC1 (9):
            SoC 1 thermal zone.
        THERMAL_ZONE_ID_SOC2 (10):
            SoC 2 thermal zone.
    """
    THERMAL_ZONE_ID_UNSPECIFIED = 0
    """Unspecified thermal zone."""
    THERMAL_ZONE_ID_TJ = 1
    """Junction temperature (Tj)."""
    THERMAL_ZONE_ID_CANISTER = 2
    """Canister temperature."""
    THERMAL_ZONE_ID_CPU = 3
    """CPU thermal zone."""
    THERMAL_ZONE_ID_GPU = 4
    """GPU thermal zone."""
    THERMAL_ZONE_ID_CV0 = 5
    """Vision accelerator 0 thermal zone."""
    THERMAL_ZONE_ID_CV1 = 6
    """Vision accelerator 1 thermal zone."""
    THERMAL_ZONE_ID_CV2 = 7
    """Vision accelerator 2 thermal zone."""
    THERMAL_ZONE_ID_SOC0 = 8
    """SoC 0 thermal zone."""
    THERMAL_ZONE_ID_SOC1 = 9
    """SoC 1 thermal zone."""
    THERMAL_ZONE_ID_SOC2 = 10
    """SoC 2 thermal zone."""


class AnnotationSource(proto.Enum):
    r"""Origin of an annotation. Mirrors the AnnotationSource enum in
    Blueye Cloud.

    Attributes:
        ANNOTATION_SOURCE_UNSPECIFIED (0):
            Origin not specified.
        ANNOTATION_SOURCE_CLOUD (1):
            Created in Blueye Cloud after the dive.
        ANNOTATION_SOURCE_APP (2):
            Created in the app during the dive.
        ANNOTATION_SOURCE_DRONE (3):
            Emitted by the drone itself.
    """
    ANNOTATION_SOURCE_UNSPECIFIED = 0
    """Origin not specified."""
    ANNOTATION_SOURCE_CLOUD = 1
    """Created in Blueye Cloud after the dive."""
    ANNOTATION_SOURCE_APP = 2
    """Created in the app during the dive."""
    ANNOTATION_SOURCE_DRONE = 3
    """Emitted by the drone itself."""


class BinlogRecord(proto.Message):
    r"""Wrapper message for each entry in the drone telemetry
    logfile.
    Each entry contains the unix timestamp in UTC, the monotonic
    timestamp (time since boot), and an Any message wrapping the
    custom Blueye message.

    See separate documentation for the logfile format for more
    details.

    Attributes:
        payload (google.protobuf.any_pb2.Any):
            The log entry payload.
        unix_timestamp (google.protobuf.timestamp_pb2.Timestamp):
            Unix timestamp in UTC.
        clock_monotonic (google.protobuf.timestamp_pb2.Timestamp):
            Posix CLOCK_MONOTONIC timestamp.
    """

    payload: any_pb2.Any = proto.Field(
        proto.MESSAGE,
        number=1,
        message=any_pb2.Any,
    )
    unix_timestamp: timestamp_pb2.Timestamp = proto.Field(
        proto.MESSAGE,
        number=2,
        message=timestamp_pb2.Timestamp,
    )
    clock_monotonic: timestamp_pb2.Timestamp = proto.Field(
        proto.MESSAGE,
        number=3,
        message=timestamp_pb2.Timestamp,
    )


class LogEntry(proto.Message):
    r"""Log entry

    Used to store ROS log entries in the bez file

    Attributes:
        timestamp (google.protobuf.timestamp_pb2.Timestamp):
            Timestamp of the log entry.
        process_name (str):
            Name of the process that generated the log
            entry.
        process_id (int):
            Process ID of the log entry.
        thread_id (int):
            Thread ID of the log entry.
        source (str):
            Source of the log entry (specific class or
            named logger).
        level (blueye.protocol.types.LogEntry.LogLevel):
            Log level, info, warning, error, etc.
        message (str):
            Log message.
    """
    class LogLevel(proto.Enum):
        r"""

        Attributes:
            LOG_LEVEL_UNSPECIFIED (0):
                Unspecified log level.
            LOG_LEVEL_TRACE (1):
                Trace log level.
            LOG_LEVEL_DEBUG (2):
                Debug log level.
            LOG_LEVEL_INFO (3):
                Info log level.
            LOG_LEVEL_WARNING (4):
                Warning log level.
            LOG_LEVEL_ERROR (5):
                Error log level.
            LOG_LEVEL_CRITICAL (6):
                Critical log level.
        """
        LOG_LEVEL_UNSPECIFIED = 0
        """Unspecified log level."""
        LOG_LEVEL_TRACE = 1
        """Trace log level."""
        LOG_LEVEL_DEBUG = 2
        """Debug log level."""
        LOG_LEVEL_INFO = 3
        """Info log level."""
        LOG_LEVEL_WARNING = 4
        """Warning log level."""
        LOG_LEVEL_ERROR = 5
        """Error log level."""
        LOG_LEVEL_CRITICAL = 6
        """Critical log level."""

    timestamp: timestamp_pb2.Timestamp = proto.Field(
        proto.MESSAGE,
        number=1,
        message=timestamp_pb2.Timestamp,
    )
    process_name: str = proto.Field(
        proto.STRING,
        number=2,
    )
    process_id: int = proto.Field(
        proto.UINT64,
        number=3,
    )
    thread_id: int = proto.Field(
        proto.UINT64,
        number=4,
    )
    source: str = proto.Field(
        proto.STRING,
        number=5,
    )
    level: LogLevel = proto.Field(
        proto.ENUM,
        number=6,
        enum=LogLevel,
    )
    message: str = proto.Field(
        proto.STRING,
        number=7,
    )


class KernelLogEntry(proto.Message):
    r"""

    Attributes:
        level (blueye.protocol.types.KernelLogEntry.KernelLogLevel):
            Log level, info, warning, error, etc.
        seqnum (int):
            Sequence number of the log entry.
        timestamp (google.protobuf.timestamp_pb2.Timestamp):
            Timestamp of the log entry.
        messages (MutableSequence[str]):
            Log messages.
        fields (MutableSequence[blueye.protocol.types.KernelLogEntry.KeyValuePair]):
            List of key-value pairs.
    """
    class KernelLogLevel(proto.Enum):
        r"""Kernel log level.

        Attributes:
            KERNEL_LOG_LEVEL_UNSPECIFIED (0):
                Unspecified log level.
            KERNEL_LOG_LEVEL_EMERG (1):
                Emergency log level.
            KERNEL_LOG_LEVEL_ALERT (2):
                Alert log level.
            KERNEL_LOG_LEVEL_CRIT (3):
                Critical log level.
            KERNEL_LOG_LEVEL_ERR (4):
                Error log level.
            KERNEL_LOG_LEVEL_WARNING (5):
                Warning log level.
            KERNEL_LOG_LEVEL_NOTICE (6):
                Notice log level.
            KERNEL_LOG_LEVEL_INFO (7):
                Informational log level.
            KERNEL_LOG_LEVEL_DEBUG (8):
                Debug log level.
        """
        KERNEL_LOG_LEVEL_UNSPECIFIED = 0
        """Unspecified log level."""
        KERNEL_LOG_LEVEL_EMERG = 1
        """Emergency log level."""
        KERNEL_LOG_LEVEL_ALERT = 2
        """Alert log level."""
        KERNEL_LOG_LEVEL_CRIT = 3
        """Critical log level."""
        KERNEL_LOG_LEVEL_ERR = 4
        """Error log level."""
        KERNEL_LOG_LEVEL_WARNING = 5
        """Warning log level."""
        KERNEL_LOG_LEVEL_NOTICE = 6
        """Notice log level."""
        KERNEL_LOG_LEVEL_INFO = 7
        """Informational log level."""
        KERNEL_LOG_LEVEL_DEBUG = 8
        """Debug log level."""

    class KeyValuePair(proto.Message):
        r"""Key-value pair used for structured logging.

        Attributes:
            key (str):
                Key of the key-value pair.
            value (str):
                Value of the key-value pair.
        """

        key: str = proto.Field(
            proto.STRING,
            number=1,
        )
        value: str = proto.Field(
            proto.STRING,
            number=2,
        )

    level: KernelLogLevel = proto.Field(
        proto.ENUM,
        number=1,
        enum=KernelLogLevel,
    )
    seqnum: int = proto.Field(
        proto.UINT32,
        number=2,
    )
    timestamp: timestamp_pb2.Timestamp = proto.Field(
        proto.MESSAGE,
        number=3,
        message=timestamp_pb2.Timestamp,
    )
    messages: MutableSequence[str] = proto.RepeatedField(
        proto.STRING,
        number=4,
    )
    fields: MutableSequence[KeyValuePair] = proto.RepeatedField(
        proto.MESSAGE,
        number=5,
        message=KeyValuePair,
    )


class MotionInput(proto.Message):
    r"""If you use both values at the same time they cancel each
    other out.

    Attributes:
        surge (float):
            Forward (positive) and backwards (negative)
            movement. (-1..1).
        sway (float):
            Right (positive) and left (negative) lateral
            movement (-1..1).
        heave (float):
            Descend (positive) and ascend (negative)
            movement (-1..1).
        roll (float):
            Roll left (negative) or right (positive).
            (-1..1).
        pitch (float):
            Pitch down (negative) or up (positive).
            (-1..1).
        yaw (float):
            Clockwise (positive) and counter-clockwise
            (negative) rotation (-1..1).
        slow (float):
            Modifier used to reduce the speed of the
            motion (0..1).
        boost (float):
            Modifier used to increase the speed of the
            motion (0..1).
    """

    surge: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    sway: float = proto.Field(
        proto.FLOAT,
        number=2,
    )
    heave: float = proto.Field(
        proto.FLOAT,
        number=3,
    )
    roll: float = proto.Field(
        proto.FLOAT,
        number=7,
    )
    pitch: float = proto.Field(
        proto.FLOAT,
        number=8,
    )
    yaw: float = proto.Field(
        proto.FLOAT,
        number=4,
    )
    slow: float = proto.Field(
        proto.FLOAT,
        number=5,
    )
    boost: float = proto.Field(
        proto.FLOAT,
        number=6,
    )


class Lights(proto.Message):
    r"""Lights message used to represent the intensity of the main
    light or external lights.

    Attributes:
        value (float):
            Light intensity (0..1).
    """

    value: float = proto.Field(
        proto.FLOAT,
        number=1,
    )


class Laser(proto.Message):
    r"""Laser message used to represent the intensity of connected
    laser.
    If the laser does not support dimming but only on and off, a
    value of 0 turns the laser off, and any value above 0 turns the
    laser on.

    Attributes:
        value (float):
            Laser intensity, any value above 0 turns the
            laser on (0..1).
        modulated (bool):
            Modulate the laser at 5Hz for tracking. Only
            available on Ultra.
    """

    value: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    modulated: bool = proto.Field(
        proto.BOOL,
        number=2,
    )


class Point2D(proto.Message):
    r"""Point in 2D space.

    Attributes:
        x (float):
            X coordinate of the point (px).
        y (float):
            Y coordinate of the point (px).
    """

    x: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    y: float = proto.Field(
        proto.FLOAT,
        number=2,
    )


class LaserDetection(proto.Message):
    r"""Message representing the detection of scaling lasers in the
    main camera.
    The message contains the centroids of the detected dots, the
    distance between them in pixels, and the confidence of the
    detection. The dots are detected through temporal DFT analysis
    of 5 Hz laser modulation, isolating flickering pixels from the
    static scene background.

    Only available on Ultra.

    Attributes:
        detected (bool):
            True if the laser is detected by the drone.
        dot1 (blueye.protocol.types.Point2D):
            First dot centroid (leftmost).
        dot2 (blueye.protocol.types.Point2D):
            Second dot centroid (rightmost).
        pixel_distance (float):
            Distance between dots in pixels.
        confidence (float):
            Confidence of the detection (0..1).
        image_width (int):
            Source frame width.
        image_height (int):
            Source frame height.
        laser_width (float):
            Real world distance between the two laser
            dots (m).
        corrected_pixel_distance (float):
            Distance after lens undistortion (px).
        estimated_distance (float):
            Estimated subject distance (m).
        frame_id (int):
            Id of the camera frame the detection was
            computed from, 0 if unknown. Matches the frame
            id embedded in recorded video; ModelDetections
            describes the format.
    """

    detected: bool = proto.Field(
        proto.BOOL,
        number=1,
    )
    dot1: 'Point2D' = proto.Field(
        proto.MESSAGE,
        number=2,
        message='Point2D',
    )
    dot2: 'Point2D' = proto.Field(
        proto.MESSAGE,
        number=3,
        message='Point2D',
    )
    pixel_distance: float = proto.Field(
        proto.FLOAT,
        number=4,
    )
    confidence: float = proto.Field(
        proto.FLOAT,
        number=5,
    )
    image_width: int = proto.Field(
        proto.UINT32,
        number=6,
    )
    image_height: int = proto.Field(
        proto.UINT32,
        number=7,
    )
    laser_width: float = proto.Field(
        proto.FLOAT,
        number=8,
    )
    corrected_pixel_distance: float = proto.Field(
        proto.FLOAT,
        number=9,
    )
    estimated_distance: float = proto.Field(
        proto.FLOAT,
        number=10,
    )
    frame_id: int = proto.Field(
        proto.UINT64,
        number=11,
    )


class LatLongPosition(proto.Message):
    r"""Latitude and longitude position in WGS 84 decimal degrees
    format.

    Attributes:
        latitude (float):
            Latitude (°).
        longitude (float):
            Longitude (°).
    """

    latitude: float = proto.Field(
        proto.DOUBLE,
        number=1,
    )
    longitude: float = proto.Field(
        proto.DOUBLE,
        number=2,
    )


class ConnectionDuration(proto.Message):
    r"""Connection duration of a remote client.

    Attributes:
        value (int):
            Time since connected to drone (s).
    """

    value: int = proto.Field(
        proto.INT32,
        number=1,
    )


class AutoHeadingState(proto.Message):
    r"""Auto heading state.

    Attributes:
        enabled (bool):
            If auto heading is enabled.
    """

    enabled: bool = proto.Field(
        proto.BOOL,
        number=1,
    )


class AutoDepthState(proto.Message):
    r"""Auto depth state.

    Attributes:
        enabled (bool):
            If auto depth is enabled.
    """

    enabled: bool = proto.Field(
        proto.BOOL,
        number=1,
    )


class AutoAltitudeState(proto.Message):
    r"""Auto altitude state.

    Attributes:
        enabled (bool):
            If auto altitude is enabled.
    """

    enabled: bool = proto.Field(
        proto.BOOL,
        number=1,
    )


class StationKeepingState(proto.Message):
    r"""Station keeping state.

    Attributes:
        enabled (bool):
            If station keeping is enabled.
    """

    enabled: bool = proto.Field(
        proto.BOOL,
        number=1,
    )


class WeatherVaningState(proto.Message):
    r"""Weather vaning state.

    Attributes:
        enabled (bool):
            If weather vaning is enabled.
    """

    enabled: bool = proto.Field(
        proto.BOOL,
        number=1,
    )


class AutoPilotSurgeYawState(proto.Message):
    r"""Auto pilot surge yaw state.

    Attributes:
        enabled (bool):
            If auto pilot surge yaw is enabled.
    """

    enabled: bool = proto.Field(
        proto.BOOL,
        number=1,
    )


class AutoPilotHeaveState(proto.Message):
    r"""Auto pilot heave state.

    Attributes:
        enabled (bool):
            If auto pilot heave is enabled.
    """

    enabled: bool = proto.Field(
        proto.BOOL,
        number=1,
    )


class SpotlightState(proto.Message):
    r"""Spotlight mode parameters.

    Vision-based mode that keeps the tracked object centred in the
    frame while the pilot flies around it. Currently carries no
    parameters.

    Automatically controlled: yaw (horizontal centring) and depth
    (vertical centring).
    Pilot controlled: surge and sway.

    """


class ActiveTrackState(proto.Message):
    r"""Active track mode parameters.

    Vision-based mode that follows the tracked object, keeping it
    centred and at a constant apparent size in the frame. Currently
    carries no parameters.

    Automatically controlled: yaw (horizontal centring), depth
    (vertical centring), and surge (distance keeping).
    Pilot controlled: sway.

    """


class OrbitState(proto.Message):
    r"""Orbit mode parameters.

    Vision-based mode that circles the tracked object while keeping
    it centred in the frame.

    Automatically controlled: yaw (horizontal centring), depth
    (vertical centring), surge (distance keeping), and sway
    (tangential motion at the commanded angular rate). No degree of
    freedom is pilot controlled while orbit is active.

    Attributes:
        rate (float):
            Orbit angular rate (deg/s); positive orbits
            clockwise seen from above. Must be non-zero.
    """

    rate: float = proto.Field(
        proto.FLOAT,
        number=1,
    )


class VisionTrackingState(proto.Message):
    r"""The active vision-based tracking mode.

    The modes are mutually exclusive, which the oneof encodes: at
    most one mode is set at a time, and no field set means no vision
    tracking mode is active.

    Each mode's message documents which degrees of freedom it
    controls automatically; any degree of freedom not listed as
    automatic remains under pilot control. Pilot input on an
    automatically controlled degree of freedom is ignored while the
    mode is active.

    This message has `oneof`_ fields (mutually exclusive fields).
    For each oneof, at most one member field can be set at the same time.
    Setting any member of the oneof automatically clears all other
    members.

    .. _oneof: https://proto-plus-python.readthedocs.io/en/stable/fields.html#oneofs-mutually-exclusive-fields

    Attributes:
        spotlight (blueye.protocol.types.SpotlightState):
            Spotlight mode is active.

            This field is a member of `oneof`_ ``mode``.
        active_track (blueye.protocol.types.ActiveTrackState):
            Active track mode is active.

            This field is a member of `oneof`_ ``mode``.
        orbit (blueye.protocol.types.OrbitState):
            Orbit mode is active, at the reported angular
            rate.

            This field is a member of `oneof`_ ``mode``.
    """

    spotlight: 'SpotlightState' = proto.Field(
        proto.MESSAGE,
        number=1,
        oneof='mode',
        message='SpotlightState',
    )
    active_track: 'ActiveTrackState' = proto.Field(
        proto.MESSAGE,
        number=2,
        oneof='mode',
        message='ActiveTrackState',
    )
    orbit: 'OrbitState' = proto.Field(
        proto.MESSAGE,
        number=3,
        oneof='mode',
        message='OrbitState',
    )


class ControlMode(proto.Message):
    r"""Control mode from drone supervisor

    Attributes:
        auto_depth (bool):
            If auto depth is enabled.
        auto_heading (bool):
            If auto heading is enabled.
        auto_altitude (bool):
            If auto altitude is enabled.
        station_keeping (bool):
            If station keeping is enabled.
        weather_vaning (bool):
            If weather vaning is enabled.
        auto_pilot_surge_yaw (bool):
            If auto pilot surge yaw is enabled.
        auto_pilot_heave (bool):
            If auto pilot heave is enabled.
        vision_tracking (blueye.protocol.types.VisionTrackingState):
            The active vision-based tracking mode, if
            any.
    """

    auto_depth: bool = proto.Field(
        proto.BOOL,
        number=1,
    )
    auto_heading: bool = proto.Field(
        proto.BOOL,
        number=2,
    )
    auto_altitude: bool = proto.Field(
        proto.BOOL,
        number=3,
    )
    station_keeping: bool = proto.Field(
        proto.BOOL,
        number=4,
    )
    weather_vaning: bool = proto.Field(
        proto.BOOL,
        number=5,
    )
    auto_pilot_surge_yaw: bool = proto.Field(
        proto.BOOL,
        number=6,
    )
    auto_pilot_heave: bool = proto.Field(
        proto.BOOL,
        number=7,
    )
    vision_tracking: 'VisionTrackingState' = proto.Field(
        proto.MESSAGE,
        number=8,
        message='VisionTrackingState',
    )


class TiltStabilizationState(proto.Message):
    r"""Tilt stabilization state.

    Blueye drones with mechanical tilt has the ability to enable
    camera stabilization.

    Attributes:
        enabled (bool):
            If tilt stabilization is enabled.
    """

    enabled: bool = proto.Field(
        proto.BOOL,
        number=1,
    )


class SystemTime(proto.Message):
    r"""System time.

    Attributes:
        unix_timestamp (google.protobuf.timestamp_pb2.Timestamp):
            Unix timestamp.
    """

    unix_timestamp: timestamp_pb2.Timestamp = proto.Field(
        proto.MESSAGE,
        number=1,
        message=timestamp_pb2.Timestamp,
    )


class GripperVelocities(proto.Message):
    r"""Gripper velocity values.

    Rotating velocity is only used if the gripper supports rotation.

    Attributes:
        grip_velocity (float):
            The gripping velocity (-1.0..1.0).
        rotate_velocity (float):
            The rotating velocity (-1.0..1.0).
    """

    grip_velocity: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    rotate_velocity: float = proto.Field(
        proto.FLOAT,
        number=2,
    )


class CartesianManipulatorInput(proto.Message):
    r"""Cartesian velocity of the end of a manipulator arm, in the
    drone body frame.
    Each value is normalized (-1.0..1.0) and scaled by the drone to
    its configured maximum speed.

    Attributes:
        x (float):
            Forward (positive) and backward (negative).
        y (float):
            Right (positive) and left (negative).
        z (float):
            Down (positive) and up (negative).
    """

    x: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    y: float = proto.Field(
        proto.FLOAT,
        number=2,
    )
    z: float = proto.Field(
        proto.FLOAT,
        number=3,
    )


class CylindricalManipulatorInput(proto.Message):
    r"""Cylindrical velocity of the end of a manipulator arm, about
    the axis of the arm's base joint.
    Each value is normalized (-1.0..1.0) and scaled by the drone to
    its configured maximum speed.

    Attributes:
        radial (float):
            Out from the base axis (positive) and in
            towards it (negative).
        vertical (float):
            Along the base axis: down (positive) and up
            (negative), as in the drone body frame.
        azimuth (float):
            Swing about the base axis: clockwise seen
            from above (positive).
    """

    radial: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    vertical: float = proto.Field(
        proto.FLOAT,
        number=2,
    )
    azimuth: float = proto.Field(
        proto.FLOAT,
        number=3,
    )


class KnownPoseManipulatorInput(proto.Message):
    r"""Movement of a manipulator arm towards a named pose, along a
    path the drone chooses.
    Hold-to-run: the arm moves only while the velocity is above
    zero, and resumes from wherever it stopped.

    Attributes:
        pose (blueye.protocol.types.ManipulatorPose):
            The pose to move towards.
        velocity (float):
            Speed along the path (0.0..1.0): 0 holds the
            arm where it is.
    """

    pose: 'ManipulatorPose' = proto.Field(
        proto.ENUM,
        number=1,
        enum='ManipulatorPose',
    )
    velocity: float = proto.Field(
        proto.FLOAT,
        number=2,
    )


class Gripper(proto.Message):
    r"""Gripper state: of its arm too, when the gripper is a
    manipulator arm.

    Attributes:
        mode (blueye.protocol.types.ManipulatorControlMode):
            How the arm input of the last command was
            read.
        joint_positions (MutableSequence[float]):
            Joint positions from the jaws to the base:
            jaws opening (m), then joint angles (rad).
        end_position (blueye.protocol.types.Vector3):
            Position of the base of the jaws in the drone
            body frame (m).
        at_limit (bool):
            A joint at the end of its range keeps the arm
            from going further.
        collision (bool):
            The arm stopped itself short of an obstacle
            or of itself.
        holding (bool):
            The jaws closed on something.
        fault (bool):
            A joint reports a hardware fault.
        moving_to (blueye.protocol.types.ManipulatorPose):
            Named pose the arm is moving towards, if any.
    """

    mode: 'ManipulatorControlMode' = proto.Field(
        proto.ENUM,
        number=1,
        enum='ManipulatorControlMode',
    )
    joint_positions: MutableSequence[float] = proto.RepeatedField(
        proto.FLOAT,
        number=2,
    )
    end_position: 'Vector3' = proto.Field(
        proto.MESSAGE,
        number=3,
        message='Vector3',
    )
    at_limit: bool = proto.Field(
        proto.BOOL,
        number=4,
    )
    collision: bool = proto.Field(
        proto.BOOL,
        number=5,
    )
    holding: bool = proto.Field(
        proto.BOOL,
        number=6,
    )
    fault: bool = proto.Field(
        proto.BOOL,
        number=7,
    )
    moving_to: 'ManipulatorPose' = proto.Field(
        proto.ENUM,
        number=8,
        enum='ManipulatorPose',
    )


class ReachHardwareStatus(proto.Message):
    r"""Hardware status flags a device of a Reach Robotics gripper
    raises about itself, named as Reach names them. A gripper of
    another make would need flags of its own.

    Attributes:
        flash_failed_read (bool):
            Reading the device's flash memory failed.
        over_humidity (bool):
            Humidity in the housing is too high: water
            may have got in.
        over_temperature (bool):
            The housing is too hot.
        comms_serial_error (bool):
            Error on the serial line.
        comms_crc_error (bool):
            A packet failed its checksum.
        motor_driver_fault (bool):
            The motor driver reports a fault.
        encoder_position_error (bool):
            The position encoder reads an invalid
            position.
        encoder_not_detected (bool):
            The position encoder is not detected.
        device_axis_conflict (bool):
            Another device has the same axis.
        motor_not_connected (bool):
            The motor is not connected.
        motor_over_current (bool):
            The motor draws too much current.
        input_encoder_position_error (bool):
            The input encoder reads an invalid position.
        device_id_conflict (bool):
            Another device has the same ID.
        over_pressure (bool):
            Pressure in the housing is too high: the seal
            may have failed.
        motor_driver_over_current_and_under_voltage (bool):
            Over current or under voltage in the motor
            driver.
        motor_driver_over_temperature (bool):
            The motor driver is too hot.
        joint_service_due (bool):
            The device is due for service.
        encoder_fault (bool):
            The position encoder reports a fault.
        low_supply_voltage (bool):
            The supply voltage is too low.
        position_report_not_received (bool):
            A position report the device waits for has
            not arrived.
    """

    flash_failed_read: bool = proto.Field(
        proto.BOOL,
        number=1,
    )
    over_humidity: bool = proto.Field(
        proto.BOOL,
        number=2,
    )
    over_temperature: bool = proto.Field(
        proto.BOOL,
        number=3,
    )
    comms_serial_error: bool = proto.Field(
        proto.BOOL,
        number=4,
    )
    comms_crc_error: bool = proto.Field(
        proto.BOOL,
        number=5,
    )
    motor_driver_fault: bool = proto.Field(
        proto.BOOL,
        number=6,
    )
    encoder_position_error: bool = proto.Field(
        proto.BOOL,
        number=7,
    )
    encoder_not_detected: bool = proto.Field(
        proto.BOOL,
        number=8,
    )
    device_axis_conflict: bool = proto.Field(
        proto.BOOL,
        number=9,
    )
    motor_not_connected: bool = proto.Field(
        proto.BOOL,
        number=10,
    )
    motor_over_current: bool = proto.Field(
        proto.BOOL,
        number=11,
    )
    input_encoder_position_error: bool = proto.Field(
        proto.BOOL,
        number=12,
    )
    device_id_conflict: bool = proto.Field(
        proto.BOOL,
        number=13,
    )
    over_pressure: bool = proto.Field(
        proto.BOOL,
        number=14,
    )
    motor_driver_over_current_and_under_voltage: bool = proto.Field(
        proto.BOOL,
        number=15,
    )
    motor_driver_over_temperature: bool = proto.Field(
        proto.BOOL,
        number=16,
    )
    joint_service_due: bool = proto.Field(
        proto.BOOL,
        number=17,
    )
    encoder_fault: bool = proto.Field(
        proto.BOOL,
        number=18,
    )
    low_supply_voltage: bool = proto.Field(
        proto.BOOL,
        number=19,
    )
    position_report_not_received: bool = proto.Field(
        proto.BOOL,
        number=20,
    )


class GripperDeviceDiagnostics(proto.Message):
    r"""Health of one device of a gripper: a joint, or a device of its own.

    A value the device did not report is 0, with its is_*_valid false.

    Attributes:
        address (int):
            Address of the device on the gripper's bus.
            On a Reach Robotics arm, 1 is the jaws.
        supply_voltage (float):
            Supply voltage (V).
        is_supply_voltage_valid (bool):
            True when the device reported its supply
            voltage.
        temperature (float):
            Temperature in the housing (°C).
        is_temperature_valid (bool):
            True when the device reported the temperature
            in its housing.
        humidity (float):
            Relative humidity in the housing (%).
        is_humidity_valid (bool):
            True when the device reported the humidity in
            its housing.
        internal_pressure (float):
            Absolute pressure in the housing (bar), a
            partial vacuum: a rise can mean a leak.
        is_internal_pressure_valid (bool):
            True when the device reported the pressure in
            its housing.
        current (float):
            Motor current (A).
        is_current_valid (bool):
            True when the device reported its motor
            current.
        hardware_status (blueye.protocol.types.ReachHardwareStatus):
            Flags the device reported, and those it
            raised since the last report. Not set if the
            device sent no hardware status.
    """

    address: int = proto.Field(
        proto.UINT32,
        number=1,
    )
    supply_voltage: float = proto.Field(
        proto.FLOAT,
        number=2,
    )
    is_supply_voltage_valid: bool = proto.Field(
        proto.BOOL,
        number=8,
    )
    temperature: float = proto.Field(
        proto.FLOAT,
        number=3,
    )
    is_temperature_valid: bool = proto.Field(
        proto.BOOL,
        number=9,
    )
    humidity: float = proto.Field(
        proto.FLOAT,
        number=4,
    )
    is_humidity_valid: bool = proto.Field(
        proto.BOOL,
        number=10,
    )
    internal_pressure: float = proto.Field(
        proto.FLOAT,
        number=5,
    )
    is_internal_pressure_valid: bool = proto.Field(
        proto.BOOL,
        number=11,
    )
    current: float = proto.Field(
        proto.FLOAT,
        number=6,
    )
    is_current_valid: bool = proto.Field(
        proto.BOOL,
        number=12,
    )
    hardware_status: 'ReachHardwareStatus' = proto.Field(
        proto.MESSAGE,
        number=7,
        message='ReachHardwareStatus',
    )


class GripperInfo(proto.Message):
    r"""Identity of a gripper: what it is, and what it reports of
    itself.
    A value the gripper does not report is empty.

    Attributes:
        guest_port_number (blueye.protocol.types.GuestPortNumber):
            Guest port the gripper is on.
        device_id (blueye.protocol.types.GuestPortDeviceID):
            What the gripper is, as its guest-port
            connector names it.
        serial_number (str):
            Serial number of the gripper, such as 5854.
        model_number (str):
            Model number of the gripper, such as 5001 for
            a Reach Alpha 5 or 2130 for a Reach Alpha 2.
        firmware_version (str):
            Firmware version of the gripper, such as
            5.2.0.
    """

    guest_port_number: 'GuestPortNumber' = proto.Field(
        proto.ENUM,
        number=1,
        enum='GuestPortNumber',
    )
    device_id: 'GuestPortDeviceID' = proto.Field(
        proto.ENUM,
        number=2,
        enum='GuestPortDeviceID',
    )
    serial_number: str = proto.Field(
        proto.STRING,
        number=3,
    )
    model_number: str = proto.Field(
        proto.STRING,
        number=4,
    )
    firmware_version: str = proto.Field(
        proto.STRING,
        number=5,
    )


class GripperDiagnostics(proto.Message):
    r"""Health of a gripper and its devices, for diagnostics.

    Attributes:
        devices (MutableSequence[blueye.protocol.types.GripperDeviceDiagnostics]):
            One for each device of the gripper that
            answered.
        guest_port_number (blueye.protocol.types.GuestPortNumber):
            Guest port the gripper is on.
    """

    devices: MutableSequence['GripperDeviceDiagnostics'] = proto.RepeatedField(
        proto.MESSAGE,
        number=1,
        message='GripperDeviceDiagnostics',
    )
    guest_port_number: 'GuestPortNumber' = proto.Field(
        proto.ENUM,
        number=2,
        enum='GuestPortNumber',
    )


class ClientInfo(proto.Message):
    r"""Information about a remote client.

    Attributes:
        type_ (str):
            The type of client (such as Blueye App,
            Observer App, SDK, etc).
        version (str):
            Client software version string.
        device_type (str):
            Device type, such as mobile, tablet, or
            computer.
        platform (str):
            Platform, such as iOS, Android, Linux, etc.
        platform_version (str):
            Platform software version string.
        name (str):
            Name of the client.
        is_observer (bool):
            If the client should be connected as an
            observer or not.
    """

    type_: str = proto.Field(
        proto.STRING,
        number=1,
    )
    version: str = proto.Field(
        proto.STRING,
        number=2,
    )
    device_type: str = proto.Field(
        proto.STRING,
        number=3,
    )
    platform: str = proto.Field(
        proto.STRING,
        number=4,
    )
    platform_version: str = proto.Field(
        proto.STRING,
        number=5,
    )
    name: str = proto.Field(
        proto.STRING,
        number=6,
    )
    is_observer: bool = proto.Field(
        proto.BOOL,
        number=7,
    )


class ConnectedClient(proto.Message):
    r"""Information about a connected client with an id assigned by
    the drone.

    Attributes:
        client_id (int):
            The assigned client id.
        client_info (blueye.protocol.types.ClientInfo):
            Client information.
    """

    client_id: int = proto.Field(
        proto.UINT32,
        number=1,
    )
    client_info: 'ClientInfo' = proto.Field(
        proto.MESSAGE,
        number=2,
        message='ClientInfo',
    )


class RecordState(proto.Message):
    r"""Camera recording state.

    Attributes:
        main_is_recording (bool):
            If the main camera is recording.
        main_seconds (int):
            Main record time (s).
        main_fps (float):
            Main record fps.
        guestport_is_recording (bool):
            If the guestport camera is recording.
        guestport_seconds (int):
            Guestport record time (s).
        guestport_fps (float):
            Guestport record fps.
        multibeam_is_recording (bool):
            If the multibeam is recording.
        multibeam_seconds (int):
            Multibeam record time (s).
        multibeam_fps (float):
            Multibeam record fps.
        main_storage_location (blueye.protocol.types.StorageLocation):
            Storage location used for main camera
            recording.
        guestport_storage_location (blueye.protocol.types.StorageLocation):
            Storage location used for guestport camera
            recording.
        multibeam_storage_location (blueye.protocol.types.StorageLocation):
            Storage location used for multibeam
            recording.
    """

    main_is_recording: bool = proto.Field(
        proto.BOOL,
        number=1,
    )
    main_seconds: int = proto.Field(
        proto.INT32,
        number=2,
    )
    main_fps: float = proto.Field(
        proto.FLOAT,
        number=7,
    )
    guestport_is_recording: bool = proto.Field(
        proto.BOOL,
        number=3,
    )
    guestport_seconds: int = proto.Field(
        proto.INT32,
        number=4,
    )
    guestport_fps: float = proto.Field(
        proto.FLOAT,
        number=8,
    )
    multibeam_is_recording: bool = proto.Field(
        proto.BOOL,
        number=5,
    )
    multibeam_seconds: int = proto.Field(
        proto.INT32,
        number=6,
    )
    multibeam_fps: float = proto.Field(
        proto.FLOAT,
        number=9,
    )
    main_storage_location: 'StorageLocation' = proto.Field(
        proto.ENUM,
        number=10,
        enum='StorageLocation',
    )
    guestport_storage_location: 'StorageLocation' = proto.Field(
        proto.ENUM,
        number=11,
        enum='StorageLocation',
    )
    multibeam_storage_location: 'StorageLocation' = proto.Field(
        proto.ENUM,
        number=12,
        enum='StorageLocation',
    )


class TimeLapseState(proto.Message):
    r"""Time-lapse state published if time-lapse mission is running.

    Attributes:
        interval (float):
            Interval between photos.
        photos_taken (int):
            Number of photos taken.
        interval_type (blueye.protocol.types.IntervalType):
            Interval type for photos, distance or time.
    """

    interval: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    photos_taken: int = proto.Field(
        proto.INT32,
        number=2,
    )
    interval_type: 'IntervalType' = proto.Field(
        proto.ENUM,
        number=3,
        enum='IntervalType',
    )


class WaterDensity(proto.Message):
    r"""Water density.

    Used to specify the water density the drone is operating in, to
    achieve more accurate depth measurements, f. ex. influenced by
    salinity.

    Attributes:
        value (float):
            Water density (g/l).
    """

    value: float = proto.Field(
        proto.FLOAT,
        number=1,
    )


class PingerConfiguration(proto.Message):
    r"""Pinger configuration.

    Used to specify the configuration the BR 1D-Pinger.

    Attributes:
        mounting_direction (blueye.protocol.types.PingerConfiguration.MountingDirection):
            Mounting direction of the pinger.
    """
    class MountingDirection(proto.Enum):
        r"""

        Attributes:
            MOUNTING_DIRECTION_UNSPECIFIED (0):
                Mounting direction is unspecified.
            MOUNTING_DIRECTION_FORWARDS (1):
                Pointing forwards from the drones
                perspective.
            MOUNTING_DIRECTION_DOWNWARDS (2):
                Pointing downwards from the drones
                perspective.
        """
        MOUNTING_DIRECTION_UNSPECIFIED = 0
        """Mounting direction is unspecified."""
        MOUNTING_DIRECTION_FORWARDS = 1
        """Pointing forwards from the drones perspective."""
        MOUNTING_DIRECTION_DOWNWARDS = 2
        """Pointing downwards from the drones perspective."""

    mounting_direction: MountingDirection = proto.Field(
        proto.ENUM,
        number=1,
        enum=MountingDirection,
    )


class WaterTemperature(proto.Message):
    r"""Water temperature measured by the drone's combined depth and
    temperature sensor.

    Attributes:
        value (float):
            Water temperature (°C).
    """

    value: float = proto.Field(
        proto.FLOAT,
        number=1,
    )


class CPUTemperature(proto.Message):
    r"""CPU temperature (deprecated, use SystemPerformanceInfo.thermal_zones
    instead).

    Attributes:
        value (float):
            CPU temperature (°C).
    """

    value: float = proto.Field(
        proto.FLOAT,
        number=1,
    )


class CanisterTemperature(proto.Message):
    r"""Canister temperature.

    Temperature measured in the top or bottom canister of the drone.

    Attributes:
        temperature (float):
            Temperature (°C).
    """

    temperature: float = proto.Field(
        proto.FLOAT,
        number=3,
    )


class CanisterHumidity(proto.Message):
    r"""Canister humidity.

    Humidity measured in the top or bottom canister of the drone.

    Attributes:
        humidity (float):
            Air humidity (%).
    """

    humidity: float = proto.Field(
        proto.FLOAT,
        number=3,
    )


class PowerCanister(proto.Message):
    r"""Sensor readings inside the X7 power canister.

    Attributes:
        front_esc (blueye.protocol.types.PowerCanister.Sensors):
            Front ESC board; absent when no recent
            reading is available.
        rear_esc (blueye.protocol.types.PowerCanister.Sensors):
            Rear ESC board; absent when no recent reading
            is available.
    """

    class Sensors(proto.Message):
        r"""Sensor readings from an ESC board.

        Attributes:
            temperature (float):
                Temperature (°C).
            humidity (float):
                Relative humidity (%).
        """

        temperature: float = proto.Field(
            proto.FLOAT,
            number=1,
        )
        humidity: float = proto.Field(
            proto.FLOAT,
            number=2,
        )

    front_esc: Sensors = proto.Field(
        proto.MESSAGE,
        number=1,
        message=Sensors,
    )
    rear_esc: Sensors = proto.Field(
        proto.MESSAGE,
        number=2,
        message=Sensors,
    )


class Battery(proto.Message):
    r"""Essential battery information.

    Attributes:
        voltage (float):
            Battery voltage (V).
        level (float):
            Battery level (0..1).
        temperature (float):
            Battery temperature (°C).
    """

    voltage: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    level: float = proto.Field(
        proto.FLOAT,
        number=2,
    )
    temperature: float = proto.Field(
        proto.FLOAT,
        number=3,
    )


class BatteryBQ40Z50(proto.Message):
    r"""Battery information message.

    Detailed information about all aspects of the connected Blueye
    Smart Battery, using the BQ40Z50 BMS.

    Attributes:
        voltage (blueye.protocol.types.BatteryBQ40Z50.Voltage):
            Voltage of the battery cells.
        temperature (blueye.protocol.types.BatteryBQ40Z50.Temperature):
            Temperature of the battery cells.
        status (blueye.protocol.types.BatteryBQ40Z50.BatteryStatus):
            Battery status flags.
        current (float):
            Measured current from the coulomb counter
            (A).
        average_current (float):
            Average current (A).
        relative_state_of_charge (float):
            Predicted remaining battery capacity as a
            factor of full capacity (0..1).
        absolute_state_of_charge (float):
            Predicted remaining battery capacity (0..1).
        calculated_state_of_charge (float):
            Calculated state of charge (0..1).
        remaining_capacity (float):
            Predicted remaining battery capacity (Ah).
        full_charge_capacity (float):
            Predicted battery capacity when fully charged
            (Ah).
        runtime_to_empty (int):
            Predicted remaining battery capacity based on
            the present rate of discharge (s).
        average_time_to_empty (int):
            Predicted remaining battery capacity based on
            average_current (s).
        average_time_to_full (int):
            Predicted time-to-full charge based on average_current (s).
        charging_current (float):
            Desired charging current (A).
        charging_voltage (float):
            Desired charging voltage (V).
        cycle_count (int):
            Number of charging cycles.
        design_capacity (float):
            Design capacity (Ah).
        manufacture_date (google.protobuf.timestamp_pb2.Timestamp):
            Manufacture date.
        serial_number (int):
            Serial number.
        manufacturer_name (str):
            Manufacturer name.
        device_name (str):
            Device name.
        device_chemistry (str):
            Battery chemistry.
        lifetimes (blueye.protocol.types.BatteryBQ40Z50.BatteryLifetimes):
            Battery lifetimes.
        safety_events (blueye.protocol.types.BatteryBQ40Z50.BatterySafetyEvents):
            Battery safety events.
        charging_events (blueye.protocol.types.BatteryBQ40Z50.BatteryChargingEvents):
            Battery charging events.
    """

    class Voltage(proto.Message):
        r"""Battery voltage levels.

        Attributes:
            total (float):
                Battery pack voltage level (V).
            cell_1 (float):
                Cell 1 voltage level (V).
            cell_2 (float):
                Vell 2 voltage level (V).
            cell_3 (float):
                Cell 3 voltage level (V).
            cell_4 (float):
                Cell 4 voltage level (V).
        """

        total: float = proto.Field(
            proto.FLOAT,
            number=1,
        )
        cell_1: float = proto.Field(
            proto.FLOAT,
            number=2,
        )
        cell_2: float = proto.Field(
            proto.FLOAT,
            number=3,
        )
        cell_3: float = proto.Field(
            proto.FLOAT,
            number=4,
        )
        cell_4: float = proto.Field(
            proto.FLOAT,
            number=5,
        )

    class Temperature(proto.Message):
        r"""Battery temperature.

        Attributes:
            average (float):
                Average temperature accross cells (°C).
            cell_1 (float):
                Cell 1 temperature (°C).
            cell_2 (float):
                Cell 2 temperature (°C).
            cell_3 (float):
                Cell 3 temperature (°C).
            cell_4 (float):
                Cell 4 temperature (°C).
        """

        average: float = proto.Field(
            proto.FLOAT,
            number=1,
        )
        cell_1: float = proto.Field(
            proto.FLOAT,
            number=2,
        )
        cell_2: float = proto.Field(
            proto.FLOAT,
            number=3,
        )
        cell_3: float = proto.Field(
            proto.FLOAT,
            number=4,
        )
        cell_4: float = proto.Field(
            proto.FLOAT,
            number=5,
        )

    class BatteryStatus(proto.Message):
        r"""Battery status from BQ40Z50 ref data sheet 0x16.

        Attributes:
            overcharged_alarm (bool):

            terminate_charge_alarm (bool):

            over_temperature_alarm (bool):

            terminate_discharge_alarm (bool):

            remaining_capacity_alarm (bool):

            remaining_time_alarm (bool):

            initialization (bool):

            discharging_or_relax (bool):

            fully_charged (bool):

            fully_discharged (bool):

            error (blueye.protocol.types.BatteryBQ40Z50.BatteryStatus.BatteryError):
                Battery error codes.
        """
        class BatteryError(proto.Enum):
            r"""Battery error code from BQ40Z50 BMS data sheet.

            Attributes:
                BATTERY_ERROR_UNSPECIFIED (0):
                    No description available.
                BATTERY_ERROR_OK (1):
                    No description available.
                BATTERY_ERROR_BUSY (2):
                    No description available.
                BATTERY_ERROR_RESERVED_COMMAND (3):
                    No description available.
                BATTERY_ERROR_UNSUPPORTED_COMMAND (4):
                    No description available.
                BATTERY_ERROR_ACCESS_DENIED (5):
                    No description available.
                BATTERY_ERROR_OVERFLOW_UNDERFLOW (6):
                    No description available.
                BATTERY_ERROR_BAD_SIZE (7):
                    No description available.
                BATTERY_ERROR_UNKNOWN_ERROR (8):
                    No description available.
            """
            BATTERY_ERROR_UNSPECIFIED = 0
            BATTERY_ERROR_OK = 1
            BATTERY_ERROR_BUSY = 2
            BATTERY_ERROR_RESERVED_COMMAND = 3
            BATTERY_ERROR_UNSUPPORTED_COMMAND = 4
            BATTERY_ERROR_ACCESS_DENIED = 5
            BATTERY_ERROR_OVERFLOW_UNDERFLOW = 6
            BATTERY_ERROR_BAD_SIZE = 7
            BATTERY_ERROR_UNKNOWN_ERROR = 8

        overcharged_alarm: bool = proto.Field(
            proto.BOOL,
            number=1,
        )
        terminate_charge_alarm: bool = proto.Field(
            proto.BOOL,
            number=2,
        )
        over_temperature_alarm: bool = proto.Field(
            proto.BOOL,
            number=3,
        )
        terminate_discharge_alarm: bool = proto.Field(
            proto.BOOL,
            number=4,
        )
        remaining_capacity_alarm: bool = proto.Field(
            proto.BOOL,
            number=5,
        )
        remaining_time_alarm: bool = proto.Field(
            proto.BOOL,
            number=6,
        )
        initialization: bool = proto.Field(
            proto.BOOL,
            number=7,
        )
        discharging_or_relax: bool = proto.Field(
            proto.BOOL,
            number=8,
        )
        fully_charged: bool = proto.Field(
            proto.BOOL,
            number=9,
        )
        fully_discharged: bool = proto.Field(
            proto.BOOL,
            number=10,
        )
        error: 'BatteryBQ40Z50.BatteryStatus.BatteryError' = proto.Field(
            proto.ENUM,
            number=11,
            enum='BatteryBQ40Z50.BatteryStatus.BatteryError',
        )

    class BatteryLifetimes(proto.Message):
        r"""

        Attributes:
            max_cell_voltages (blueye.protocol.types.BatteryBQ40Z50.BatteryLifetimes.CellVoltages):
                Maximum reported cell voltages.
            min_cell_voltages (blueye.protocol.types.BatteryBQ40Z50.BatteryLifetimes.CellVoltages):
                Minimum reported cell voltages.
            max_delta_cell_voltage (float):
                Max delta between cells (V).
            max_charge_current (float):
                Max reported current in the charge direction
                (A).
            max_discharge_current (float):
                Max reported current in the discharge
                direction (A).
            max_avg_discharge_current (float):
                Max reported average current in the discharge
                direction (A).
            max_avg_discharge_power (float):
                Max reported power in discharge direction
                (W).
            max_cell_temperature (float):
                Max reported cell temperature (°C).
            min_cell_temperature (float):
                Min reported cell temperature (°C).
            max_delta_cell_temperature (float):
                Max reported temperature delta for TSx inputs
                configured as cell temperature (°C).
            max_temperature_internal_sensor (float):
                Max reported internal temperature sensor
                temperature (°C).
            min_temperature_internal_sensor (float):
                Min reported internal temperature sensor
                temperature (°C).
            max_temperature_fet (float):
                Max reported FET temperature (°C).
        """

        class CellVoltages(proto.Message):
            r"""

            Attributes:
                cell_1 (float):
                    Voltage for cell number 1 (V).
                cell_2 (float):
                    Voltage for cell number 2 (V).
                cell_3 (float):
                    Voltage for cell number 3 (V).
                cell_4 (float):
                    Voltage for cell number 4 (V).
            """

            cell_1: float = proto.Field(
                proto.FLOAT,
                number=1,
            )
            cell_2: float = proto.Field(
                proto.FLOAT,
                number=2,
            )
            cell_3: float = proto.Field(
                proto.FLOAT,
                number=3,
            )
            cell_4: float = proto.Field(
                proto.FLOAT,
                number=4,
            )

        max_cell_voltages: 'BatteryBQ40Z50.BatteryLifetimes.CellVoltages' = proto.Field(
            proto.MESSAGE,
            number=1,
            message='BatteryBQ40Z50.BatteryLifetimes.CellVoltages',
        )
        min_cell_voltages: 'BatteryBQ40Z50.BatteryLifetimes.CellVoltages' = proto.Field(
            proto.MESSAGE,
            number=2,
            message='BatteryBQ40Z50.BatteryLifetimes.CellVoltages',
        )
        max_delta_cell_voltage: float = proto.Field(
            proto.FLOAT,
            number=3,
        )
        max_charge_current: float = proto.Field(
            proto.FLOAT,
            number=4,
        )
        max_discharge_current: float = proto.Field(
            proto.FLOAT,
            number=5,
        )
        max_avg_discharge_current: float = proto.Field(
            proto.FLOAT,
            number=6,
        )
        max_avg_discharge_power: float = proto.Field(
            proto.FLOAT,
            number=7,
        )
        max_cell_temperature: float = proto.Field(
            proto.FLOAT,
            number=8,
        )
        min_cell_temperature: float = proto.Field(
            proto.FLOAT,
            number=9,
        )
        max_delta_cell_temperature: float = proto.Field(
            proto.FLOAT,
            number=10,
        )
        max_temperature_internal_sensor: float = proto.Field(
            proto.FLOAT,
            number=11,
        )
        min_temperature_internal_sensor: float = proto.Field(
            proto.FLOAT,
            number=12,
        )
        max_temperature_fet: float = proto.Field(
            proto.FLOAT,
            number=13,
        )

    class BatterySafetyEvents(proto.Message):
        r"""

        Attributes:
            cov_events_count (int):
                Number of cell over voltage (COV) events
                (events).
            cov_last_event (int):
                Last COV event in cycle count cycles
                (cycles).
            cuv_events_count (int):
                Number of cell under voltage (CUV) events
                (events).
            cuv_last_event (int):
                Last CUV event in cycle count cycles
                (cycles).
            ocd1_events_count (int):
                Number of over current in Discharge 1 (OCD1)
                events (events).
            ocd1_last_event (int):
                Last OCD1 event in cycle count cycles
                (cycles).
            ocd2_events_count (int):
                Number of over current in Discharge 2 (OCD2)
                events (events).
            ocd2_last_event (int):
                Last OCD2 event in cycle count cycles
                (cycles).
            occ1_events_count (int):
                Number of over current in Charge 1 (OCC1)
                events (events).
            occ1_last_event (int):
                Last OCC1 event in cycle count cycles
                (cycles).
            occ2_events_count (int):
                Number of over current in Charge 2 (OCC2)
                events (events).
            occ2_last_event (int):
                Last OCC2 event in cycle count cycles
                (cycles).
            aold_events_count (int):
                Number of Overload in discharge (AOLD) events
                (events).
            aold_last_event (int):
                Last AOLD event in cycle count cycles
                (cycles).
            ascd_events_count (int):
                Number of Short Circuit in Discharge (ASCD)
                events (events).
            ascd_last_event (int):
                Last ASCD event in cycle count cycles
                (cycles).
            ascc_events_count (int):
                Number of Short Circuit in Charge (ASCC)
                events (events).
            ascc_last_event (int):
                Last ASCC event in cycle count cycles
                (cycles).
            otc_events_count (int):
                Number of over temperature in Charge (OTC)
                events (events).
            otc_last_event (int):
                Last OTC event in cycle count cycles
                (cycles).
            otd_events_count (int):
                Number of over temperature in Discharge (OTD)
                events (events).
            otd_last_event (int):
                Last OTD event in cycle count cycles
                (cycles).
            otf_events_count (int):
                Number of over temperature in FET (OTF)
                events (events).
            otf_last_event (int):
                Last OTF event in cycle count cycles
                (cycles).
        """

        cov_events_count: int = proto.Field(
            proto.UINT32,
            number=1,
        )
        cov_last_event: int = proto.Field(
            proto.UINT32,
            number=2,
        )
        cuv_events_count: int = proto.Field(
            proto.UINT32,
            number=3,
        )
        cuv_last_event: int = proto.Field(
            proto.UINT32,
            number=4,
        )
        ocd1_events_count: int = proto.Field(
            proto.UINT32,
            number=5,
        )
        ocd1_last_event: int = proto.Field(
            proto.UINT32,
            number=6,
        )
        ocd2_events_count: int = proto.Field(
            proto.UINT32,
            number=7,
        )
        ocd2_last_event: int = proto.Field(
            proto.UINT32,
            number=8,
        )
        occ1_events_count: int = proto.Field(
            proto.UINT32,
            number=9,
        )
        occ1_last_event: int = proto.Field(
            proto.UINT32,
            number=10,
        )
        occ2_events_count: int = proto.Field(
            proto.UINT32,
            number=11,
        )
        occ2_last_event: int = proto.Field(
            proto.UINT32,
            number=12,
        )
        aold_events_count: int = proto.Field(
            proto.UINT32,
            number=13,
        )
        aold_last_event: int = proto.Field(
            proto.UINT32,
            number=14,
        )
        ascd_events_count: int = proto.Field(
            proto.UINT32,
            number=15,
        )
        ascd_last_event: int = proto.Field(
            proto.UINT32,
            number=16,
        )
        ascc_events_count: int = proto.Field(
            proto.UINT32,
            number=17,
        )
        ascc_last_event: int = proto.Field(
            proto.UINT32,
            number=18,
        )
        otc_events_count: int = proto.Field(
            proto.UINT32,
            number=19,
        )
        otc_last_event: int = proto.Field(
            proto.UINT32,
            number=20,
        )
        otd_events_count: int = proto.Field(
            proto.UINT32,
            number=21,
        )
        otd_last_event: int = proto.Field(
            proto.UINT32,
            number=22,
        )
        otf_events_count: int = proto.Field(
            proto.UINT32,
            number=23,
        )
        otf_last_event: int = proto.Field(
            proto.UINT32,
            number=24,
        )

    class BatteryChargingEvents(proto.Message):
        r"""

        Attributes:
            charge_termination_events_count (int):
                Total number of valid charge termination
                events (events).
            charge_termination_last_event (int):
                Last valid charge termination in cycle count
                cycles (cycles).
        """

        charge_termination_events_count: int = proto.Field(
            proto.UINT32,
            number=1,
        )
        charge_termination_last_event: int = proto.Field(
            proto.UINT32,
            number=2,
        )

    voltage: Voltage = proto.Field(
        proto.MESSAGE,
        number=1,
        message=Voltage,
    )
    temperature: Temperature = proto.Field(
        proto.MESSAGE,
        number=2,
        message=Temperature,
    )
    status: BatteryStatus = proto.Field(
        proto.MESSAGE,
        number=4,
        message=BatteryStatus,
    )
    current: float = proto.Field(
        proto.FLOAT,
        number=6,
    )
    average_current: float = proto.Field(
        proto.FLOAT,
        number=7,
    )
    relative_state_of_charge: float = proto.Field(
        proto.FLOAT,
        number=8,
    )
    absolute_state_of_charge: float = proto.Field(
        proto.FLOAT,
        number=9,
    )
    calculated_state_of_charge: float = proto.Field(
        proto.FLOAT,
        number=26,
    )
    remaining_capacity: float = proto.Field(
        proto.FLOAT,
        number=10,
    )
    full_charge_capacity: float = proto.Field(
        proto.FLOAT,
        number=11,
    )
    runtime_to_empty: int = proto.Field(
        proto.UINT32,
        number=12,
    )
    average_time_to_empty: int = proto.Field(
        proto.UINT32,
        number=13,
    )
    average_time_to_full: int = proto.Field(
        proto.UINT32,
        number=14,
    )
    charging_current: float = proto.Field(
        proto.FLOAT,
        number=17,
    )
    charging_voltage: float = proto.Field(
        proto.FLOAT,
        number=18,
    )
    cycle_count: int = proto.Field(
        proto.UINT32,
        number=19,
    )
    design_capacity: float = proto.Field(
        proto.FLOAT,
        number=20,
    )
    manufacture_date: timestamp_pb2.Timestamp = proto.Field(
        proto.MESSAGE,
        number=21,
        message=timestamp_pb2.Timestamp,
    )
    serial_number: int = proto.Field(
        proto.UINT32,
        number=22,
    )
    manufacturer_name: str = proto.Field(
        proto.STRING,
        number=23,
    )
    device_name: str = proto.Field(
        proto.STRING,
        number=24,
    )
    device_chemistry: str = proto.Field(
        proto.STRING,
        number=25,
    )
    lifetimes: BatteryLifetimes = proto.Field(
        proto.MESSAGE,
        number=27,
        message=BatteryLifetimes,
    )
    safety_events: BatterySafetyEvents = proto.Field(
        proto.MESSAGE,
        number=28,
        message=BatterySafetyEvents,
    )
    charging_events: BatteryChargingEvents = proto.Field(
        proto.MESSAGE,
        number=29,
        message=BatteryChargingEvents,
    )


class Attitude(proto.Message):
    r"""The attitude of the drone.

    Attributes:
        roll (float):
            Roll angle (-180°..180°).
        pitch (float):
            Pitch angle (-180°..180°).
        yaw (float):
            Yaw angle (-180°..180°).
    """

    roll: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    pitch: float = proto.Field(
        proto.FLOAT,
        number=2,
    )
    yaw: float = proto.Field(
        proto.FLOAT,
        number=3,
    )


class MagneticDeclination(proto.Message):
    r"""The Magnetic Declination status used to get true North
    compass readings based on location.

    Attributes:
        location_source (blueye.protocol.types.LocationSource):
            Location source used for the magnetic
            declination look-up in geographiclib.
        declination (float):
            The declination which is applied to the yaw
            field in the Attitude msg.
        location (blueye.protocol.types.LatLongPosition):
            The location used for the magnetic
            declination look-up.
    """

    location_source: 'LocationSource' = proto.Field(
        proto.ENUM,
        number=1,
        enum='LocationSource',
    )
    declination: float = proto.Field(
        proto.FLOAT,
        number=2,
    )
    location: 'LatLongPosition' = proto.Field(
        proto.MESSAGE,
        number=3,
        message='LatLongPosition',
    )


class Altitude(proto.Message):
    r"""Drone altitude over seabed, typically obtained from a DVL.

    Attributes:
        value (float):
            Drone altitude over seabed (m).
        is_valid (bool):
            If altitude is valid or not.
    """

    value: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    is_valid: bool = proto.Field(
        proto.BOOL,
        number=2,
    )


class ForwardDistance(proto.Message):
    r"""Distance to an object in front of the drone.

    Typically obtained from a 1D pinger.

    Attributes:
        value (float):
            Distance in front of drone (m).
        is_valid (bool):
            If distance reading is valid or not.
    """

    value: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    is_valid: bool = proto.Field(
        proto.BOOL,
        number=2,
    )


class PositionEstimate(proto.Message):
    r"""Position estimate from the Extended Kalman filter based
    observer if a DVL is connected.

    Attributes:
        northing (float):
            Position from reset point (m).
        easting (float):
            Position from reset point (m).
        heading (float):
            Continuous heading estimate (rad).
        surge_rate (float):
            Velocity in surge (m/s).
        sway_rate (float):
            Velocity in sway (m/s).
        yaw_rate (float):
            Rotaion rate in yaw (rad/s).
        ocean_current (float):
            Estimated ocean current (m/s).
        odometer (float):
            Travelled distance since reset (m).
        is_valid (bool):
            If the estimate can be trusted.
        global_position (blueye.protocol.types.LatLongPosition):
            Best estimate of the global position in
            decimal degrees.
        navigation_sensors (MutableSequence[blueye.protocol.types.NavigationSensorStatus]):
            List of available sensors with status.
        speed_over_ground (float):
            Speed over ground (m/s).
        course_over_ground (float):
            Course over ground (°).
        time_since_reset_sec (int):
            Time since reset (s).
        accuracy (float):
            Accuracy radius of this position at the 95th
            percentile confidence level (m).
    """

    northing: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    easting: float = proto.Field(
        proto.FLOAT,
        number=2,
    )
    heading: float = proto.Field(
        proto.FLOAT,
        number=3,
    )
    surge_rate: float = proto.Field(
        proto.FLOAT,
        number=4,
    )
    sway_rate: float = proto.Field(
        proto.FLOAT,
        number=5,
    )
    yaw_rate: float = proto.Field(
        proto.FLOAT,
        number=6,
    )
    ocean_current: float = proto.Field(
        proto.FLOAT,
        number=7,
    )
    odometer: float = proto.Field(
        proto.FLOAT,
        number=8,
    )
    is_valid: bool = proto.Field(
        proto.BOOL,
        number=9,
    )
    global_position: 'LatLongPosition' = proto.Field(
        proto.MESSAGE,
        number=10,
        message='LatLongPosition',
    )
    navigation_sensors: MutableSequence['NavigationSensorStatus'] = proto.RepeatedField(
        proto.MESSAGE,
        number=11,
        message='NavigationSensorStatus',
    )
    speed_over_ground: float = proto.Field(
        proto.FLOAT,
        number=12,
    )
    course_over_ground: float = proto.Field(
        proto.FLOAT,
        number=13,
    )
    time_since_reset_sec: int = proto.Field(
        proto.INT32,
        number=14,
    )
    accuracy: float = proto.Field(
        proto.FLOAT,
        number=15,
    )


class ResetPositionSettings(proto.Message):
    r"""Settings used when resetting the position estimate.

    Attributes:
        heading_source_during_reset (blueye.protocol.types.HeadingSource):
            Option to use the drone compass or due North
            as heading during reset.
        manual_heading (float):
            Heading in degrees (0-359).
        reset_coordinate_source (blueye.protocol.types.ResetCoordinateSource):
            Option to use the device GPS or a manual
            coordinate.
        reset_coordinate (blueye.protocol.types.LatLongPosition):
            Reset coordinate in decimal degrees.
        heading_mode (blueye.protocol.types.HeadingMode):
            Heading mode used in dead reckoning.
    """

    heading_source_during_reset: 'HeadingSource' = proto.Field(
        proto.ENUM,
        number=1,
        enum='HeadingSource',
    )
    manual_heading: float = proto.Field(
        proto.FLOAT,
        number=2,
    )
    reset_coordinate_source: 'ResetCoordinateSource' = proto.Field(
        proto.ENUM,
        number=3,
        enum='ResetCoordinateSource',
    )
    reset_coordinate: 'LatLongPosition' = proto.Field(
        proto.MESSAGE,
        number=4,
        message='LatLongPosition',
    )
    heading_mode: 'HeadingMode' = proto.Field(
        proto.ENUM,
        number=5,
        enum='HeadingMode',
    )


class DvlTransducer(proto.Message):
    r"""DVL raw transducer data.

    Attributes:
        id (int):
            Transducer ID, 3 beams for Nucleus DVL, 4
            beams for DVL A50.
        velocity (float):
            Velocity (m/s).
        distance (float):
            Distance (m).
        beam_valid (bool):
            Beam validity.
        rssi (float):
            Received signal strength indicator: strength
            of the signal received by this transducer (dBm).
        nsd (float):
            Noise spectral density: strength of the
            background noise received by this transducer
            (dBm).
    """

    id: int = proto.Field(
        proto.INT32,
        number=1,
    )
    velocity: float = proto.Field(
        proto.FLOAT,
        number=2,
    )
    distance: float = proto.Field(
        proto.FLOAT,
        number=3,
    )
    beam_valid: bool = proto.Field(
        proto.BOOL,
        number=4,
    )
    rssi: float = proto.Field(
        proto.FLOAT,
        number=5,
    )
    nsd: float = proto.Field(
        proto.FLOAT,
        number=6,
    )


class DvlVelocity(proto.Message):
    r"""DVL raw velocity data.

    Attributes:
        sensor_id (blueye.protocol.types.NavigationSensorID):
            Sensor id.
        status (int):
            Vendor-specific status of the DVL.
        delta_time (float):
            Time since last velocity measurement (ms).
        fom (float):
            Figure of merit, a measure of the accuracy of
            the velocities (m/s).
        velocity (blueye.protocol.types.Vector3):
            Velocity, x forward, y right, z down (m/s).
        is_water_tracking (bool):
            Water tracking status.
        transducers (MutableSequence[blueye.protocol.types.DvlTransducer]):
            List of transducers.
    """

    sensor_id: 'NavigationSensorID' = proto.Field(
        proto.ENUM,
        number=1,
        enum='NavigationSensorID',
    )
    status: int = proto.Field(
        proto.INT32,
        number=2,
    )
    delta_time: float = proto.Field(
        proto.FLOAT,
        number=3,
    )
    fom: float = proto.Field(
        proto.FLOAT,
        number=4,
    )
    velocity: 'Vector3' = proto.Field(
        proto.MESSAGE,
        number=5,
        message='Vector3',
    )
    is_water_tracking: bool = proto.Field(
        proto.BOOL,
        number=6,
    )
    transducers: MutableSequence['DvlTransducer'] = proto.RepeatedField(
        proto.MESSAGE,
        number=7,
        message='DvlTransducer',
    )


class Depth(proto.Message):
    r"""Water depth of the drone.

    Attributes:
        value (float):
            Drone depth below surface (m).
    """

    value: float = proto.Field(
        proto.FLOAT,
        number=1,
    )


class Reference(proto.Message):
    r"""Reference for the control system. Note that the internal heading
    reference is not relative to North, use (ControlHealth.heading_error
    + pose.yaw) instead.

    Attributes:
        surge (float):
            Reference from joystick surge input (0..1).
        sway (float):
            Reference from joystick sway input (0..1).
        heave (float):
            Reference from joystick heave input (0..1).
        yaw (float):
            Reference from joystick yaw input (0..1).
        depth (float):
            Reference drone depth below surface (m).
        heading (float):
            Reference used in auto heading mode, gyro
            based (°).
        altitude (float):
            Reference used in auto altitude mode (m).
        roll (float):
            Reference roll angle (°). Zero on drones
            without roll control.
        pitch (float):
            Reference pitch angle (°). Zero on drones
            without pitch control.
    """

    surge: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    sway: float = proto.Field(
        proto.FLOAT,
        number=2,
    )
    heave: float = proto.Field(
        proto.FLOAT,
        number=3,
    )
    yaw: float = proto.Field(
        proto.FLOAT,
        number=4,
    )
    depth: float = proto.Field(
        proto.FLOAT,
        number=5,
    )
    heading: float = proto.Field(
        proto.FLOAT,
        number=6,
    )
    altitude: float = proto.Field(
        proto.FLOAT,
        number=7,
    )
    roll: float = proto.Field(
        proto.FLOAT,
        number=8,
    )
    pitch: float = proto.Field(
        proto.FLOAT,
        number=9,
    )


class Notification(proto.Message):
    r"""Notification is used for displaying info, warnings, and
    errors to the user.

    Attributes:
        type_ (blueye.protocol.types.NotificationType):
            Notification to be displayed to the user.
        level (blueye.protocol.types.NotificationLevel):
            Level of the notification, info, warning or
            error.
        value (google.protobuf.any_pb2.Any):
            Optional value to be displayed in the
            message.
        timestamp (google.protobuf.timestamp_pb2.Timestamp):
            Timestamp of the notification.
    """

    type_: 'NotificationType' = proto.Field(
        proto.ENUM,
        number=1,
        enum='NotificationType',
    )
    level: 'NotificationLevel' = proto.Field(
        proto.ENUM,
        number=2,
        enum='NotificationLevel',
    )
    value: any_pb2.Any = proto.Field(
        proto.MESSAGE,
        number=3,
        message=any_pb2.Any,
    )
    timestamp: timestamp_pb2.Timestamp = proto.Field(
        proto.MESSAGE,
        number=4,
        message=timestamp_pb2.Timestamp,
    )


class ControlForce(proto.Message):
    r"""Control Force is used for showing the requested control force
    and moment in each degree of freedom.

    Attributes:
        surge (float):
            Force in surge (N).
        sway (float):
            Force in sway (N).
        heave (float):
            Force in heave (N).
        yaw (float):
            Moment in yaw (Nm).
        roll (float):
            Moment in roll (Nm). Zero on drones without
            roll control.
        pitch (float):
            Moment in pitch (Nm). Zero on drones without
            pitch control.
    """

    surge: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    sway: float = proto.Field(
        proto.FLOAT,
        number=2,
    )
    heave: float = proto.Field(
        proto.FLOAT,
        number=3,
    )
    yaw: float = proto.Field(
        proto.FLOAT,
        number=4,
    )
    roll: float = proto.Field(
        proto.FLOAT,
        number=5,
    )
    pitch: float = proto.Field(
        proto.FLOAT,
        number=6,
    )


class ControllerHealth(proto.Message):
    r"""Controller health is used for showing the state of the
    controller with an relative error and load from 0 to 1.

    Attributes:
        depth_error (float):
            Depth error in meters (m).
        depth_health (float):
            Depth controller load (0..1).
        heading_error (float):
            Heading error in degrees (°).
        heading_health (float):
            Heading controller load (0..1).
    """

    depth_error: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    depth_health: float = proto.Field(
        proto.FLOAT,
        number=2,
    )
    heading_error: float = proto.Field(
        proto.FLOAT,
        number=3,
    )
    heading_health: float = proto.Field(
        proto.FLOAT,
        number=4,
    )


class DiveTime(proto.Message):
    r"""Amount of time the drone has been submerged.

    The drone starts incrementing this value when the depth is above
    250 mm.

    Attributes:
        value (int):
            Number of seconds the drone has been
            submerged.
    """

    value: int = proto.Field(
        proto.INT32,
        number=1,
    )


class RecordOn(proto.Message):
    r"""Which cameras or multibeam are supposed to be recording.

    Attributes:
        main (bool):
            Record the main camera.
        guestport (bool):
            Record external camera.
        multibeam (bool):
            Record multibeam.
    """

    main: bool = proto.Field(
        proto.BOOL,
        number=1,
    )
    guestport: bool = proto.Field(
        proto.BOOL,
        number=2,
    )
    multibeam: bool = proto.Field(
        proto.BOOL,
        number=3,
    )


class StorageSpace(proto.Message):
    r"""Storage space.

    Attributes:
        total_space (int):
            Total bytes of storage space (B).
        free_space (int):
            Available bytes of storage space (B).
    """

    total_space: int = proto.Field(
        proto.INT64,
        number=1,
    )
    free_space: int = proto.Field(
        proto.INT64,
        number=2,
    )


class StoragePartition(proto.Message):
    r"""Storage partition.

    Attributes:
        storage_space (blueye.protocol.types.StorageSpace):
            The amount of storage space on the device.
        file_system_type (str):
            File system type of the removable storage
            device.
        device_path (str):
            Partition device path
        mount_path (str):
            Mount path of the partition.
        label (str):
            Label of the partition.
    """

    storage_space: 'StorageSpace' = proto.Field(
        proto.MESSAGE,
        number=1,
        message='StorageSpace',
    )
    file_system_type: str = proto.Field(
        proto.STRING,
        number=2,
    )
    device_path: str = proto.Field(
        proto.STRING,
        number=3,
    )
    mount_path: str = proto.Field(
        proto.STRING,
        number=4,
    )
    label: str = proto.Field(
        proto.STRING,
        number=5,
    )


class RemovableStorageDevice(proto.Message):
    r"""Removable storage device.

    Attributes:
        vendor_name (str):
            USB vendor name.
        model_name (str):
            Model name of the USB storage device.
        device_path (str):
            Mount path of the storage device.
        status (blueye.protocol.types.RemovableStorageDevice.Status):
            Status of the storage device.
        error_flags (blueye.protocol.types.RemovableStorageErrorFlags):
            Any active error flags for the storage
            device.
        partitions (MutableSequence[blueye.protocol.types.StoragePartition]):
            List of partitions on the storage device.
    """
    class Status(proto.Enum):
        r"""Overall status of the storage device.

        Attributes:
            STATUS_UNSPECIFIED (0):
                Unspecified.
            STATUS_READY (1):
                The storage device is valid and ready for
                use.
            STATUS_FORMATTING (2):
                The storage device is being formatted.
            STATUS_ERROR (3):
                The storage device is in an error state.
            STATUS_UNPLUGGED (4):
                The storage device is not present.
        """
        STATUS_UNSPECIFIED = 0
        """Unspecified."""
        STATUS_READY = 1
        """The storage device is valid and ready for use."""
        STATUS_FORMATTING = 2
        """The storage device is being formatted."""
        STATUS_ERROR = 3
        """The storage device is in an error state."""
        STATUS_UNPLUGGED = 4
        """The storage device is not present."""

    vendor_name: str = proto.Field(
        proto.STRING,
        number=1,
    )
    model_name: str = proto.Field(
        proto.STRING,
        number=2,
    )
    device_path: str = proto.Field(
        proto.STRING,
        number=3,
    )
    status: Status = proto.Field(
        proto.ENUM,
        number=4,
        enum=Status,
    )
    error_flags: 'RemovableStorageErrorFlags' = proto.Field(
        proto.MESSAGE,
        number=5,
        message='RemovableStorageErrorFlags',
    )
    partitions: MutableSequence['StoragePartition'] = proto.RepeatedField(
        proto.MESSAGE,
        number=6,
        message='StoragePartition',
    )


class RemovableStorageErrorFlags(proto.Message):
    r"""Error flags related to a removable storage device.

    Attributes:
        error_message (str):
            Optional error message to give additional
            information from the drone to a client about
            active error flags.
        no_partitions_found (bool):
            Device is attached but no partitions are
            found.
        multiple_partitions_found (bool):
            Multiple partitions are found.
        wrong_file_system_found (bool):
            The wrong file system is found.
        device_is_read_only (bool):
            The device is in read-only mode.
        formatting_failed (bool):
            Formatting of the device failed.
    """

    error_message: str = proto.Field(
        proto.STRING,
        number=1,
    )
    no_partitions_found: bool = proto.Field(
        proto.BOOL,
        number=2,
    )
    multiple_partitions_found: bool = proto.Field(
        proto.BOOL,
        number=3,
    )
    wrong_file_system_found: bool = proto.Field(
        proto.BOOL,
        number=4,
    )
    device_is_read_only: bool = proto.Field(
        proto.BOOL,
        number=5,
    )
    formatting_failed: bool = proto.Field(
        proto.BOOL,
        number=6,
    )


class CalibrationState(proto.Message):
    r"""Compass calibration state.

    Attributes:
        status (blueye.protocol.types.CalibrationState.Status):
            Current calibration status.
        progress_x_positive (float):
            Progress for the positive X axis (0..1).
        progress_x_negative (float):
            Progress for the negative X axis (0..1).
        progress_y_positive (float):
            Progress for the positive Y axis (0..1).
        progress_y_negative (float):
            Progress for the negative X axis (0..1).
        progress_z_positive (float):
            Progress for the positive Z axis (0..1).
        progress_z_negative (float):
            Progress for the negative Z axis (0..1).
        progress_thruster (float):
            Progress for the thruster calibration (0..1).
    """
    class Status(proto.Enum):
        r"""Status of the compass calibration procedure.

        When calibration is started, the status will indicate the active
        (up facing) axis.

        Attributes:
            STATUS_UNSPECIFIED (0):
                Unspecified status.
            STATUS_NOT_CALIBRATING (1):
                Compass is not currently calibrating.
            STATUS_CALIBRATING_NO_AXIS (2):
                Compass is calibrating but active calibration
                axis cannot be determined.
            STATUS_CALIBRATING_X_POSITIVE (3):
                Compass is calibrating and the positive X
                axis is active.
            STATUS_CALIBRATING_X_NEGATIVE (4):
                Compass is calibrating and the negative X
                axis is active.
            STATUS_CALIBRATING_Y_POSITIVE (5):
                Compass is calibrating and the positive Y
                axis is active.
            STATUS_CALIBRATING_Y_NEGATIVE (6):
                Compass is calibrating and the negative Y
                axis is active.
            STATUS_CALIBRATING_Z_POSITIVE (7):
                Compass is calibrating and the positive Z
                axis is active.
            STATUS_CALIBRATING_Z_NEGATIVE (8):
                Compass is calibrating and the negative Z
                axis is active.
            STATUS_CALIBRATING_THRUSTER (9):
                Compass is calibrating for thruster
                interference.
        """
        STATUS_UNSPECIFIED = 0
        """Unspecified status."""
        STATUS_NOT_CALIBRATING = 1
        """Compass is not currently calibrating."""
        STATUS_CALIBRATING_NO_AXIS = 2
        """Compass is calibrating but active calibration axis cannot be
        determined."""
        STATUS_CALIBRATING_X_POSITIVE = 3
        """Compass is calibrating and the positive X axis is active."""
        STATUS_CALIBRATING_X_NEGATIVE = 4
        """Compass is calibrating and the negative X axis is active."""
        STATUS_CALIBRATING_Y_POSITIVE = 5
        """Compass is calibrating and the positive Y axis is active."""
        STATUS_CALIBRATING_Y_NEGATIVE = 6
        """Compass is calibrating and the negative Y axis is active."""
        STATUS_CALIBRATING_Z_POSITIVE = 7
        """Compass is calibrating and the positive Z axis is active."""
        STATUS_CALIBRATING_Z_NEGATIVE = 8
        """Compass is calibrating and the negative Z axis is active."""
        STATUS_CALIBRATING_THRUSTER = 9
        """Compass is calibrating for thruster interference."""

    status: Status = proto.Field(
        proto.ENUM,
        number=1,
        enum=Status,
    )
    progress_x_positive: float = proto.Field(
        proto.FLOAT,
        number=2,
    )
    progress_x_negative: float = proto.Field(
        proto.FLOAT,
        number=3,
    )
    progress_y_positive: float = proto.Field(
        proto.FLOAT,
        number=4,
    )
    progress_y_negative: float = proto.Field(
        proto.FLOAT,
        number=5,
    )
    progress_z_positive: float = proto.Field(
        proto.FLOAT,
        number=6,
    )
    progress_z_negative: float = proto.Field(
        proto.FLOAT,
        number=7,
    )
    progress_thruster: float = proto.Field(
        proto.FLOAT,
        number=8,
    )


class IperfStatus(proto.Message):
    r"""Connection speed between drone and Surface Unit.

    Attributes:
        sent (float):
            Transfer rate from drone to Surface Unit
            (Mbit/s).
        received (float):
            Transfer rate from Surface Unit to drone
            (Mbit/s).
    """

    sent: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    received: float = proto.Field(
        proto.FLOAT,
        number=2,
    )


class NStreamers(proto.Message):
    r"""Number of spectators connected to video stream.

    Attributes:
        main (int):
            The number of clients to the main camera
            stream.
        guestport (int):
            The number of clients to the guestport camera
            stream.
    """

    main: int = proto.Field(
        proto.INT32,
        number=1,
    )
    guestport: int = proto.Field(
        proto.INT32,
        number=2,
    )


class TiltAngle(proto.Message):
    r"""Angle of tilt camera in degrees.

    Attributes:
        value (float):
            Tilt angle (°).
    """

    value: float = proto.Field(
        proto.FLOAT,
        number=1,
    )


class TiltVelocity(proto.Message):
    r"""Relative velocity of tilt.

    Attributes:
        value (float):
            Relative angular velocity of tilt (-1..1),
            negative means down and positive means up.
    """

    value: float = proto.Field(
        proto.FLOAT,
        number=1,
    )


class CvModelInfo(proto.Message):
    r"""Information about the drone.

    Information about a loaded computer vision model.

    Attributes:
        name (str):
            Human-readable model name (from model_meta.json).
        type_ (blueye.protocol.types.CvModelInfo.ModelType):
            Type of CV model.
        running (bool):
            Whether the model is currently running.
        device (str):
            Execution provider (e.g. "cuda", "tensorrt").
        package_id (str):
            Package directory name (e.g. "tinyyolov2_package"). Stable
            identifier.
        labels (MutableSequence[str]):
            Class names the model can detect (indexed by class_id).
        state (blueye.protocol.types.CvModelInfo.State):
            Runtime state. SOT models report
            IDLE/TRACKING/LOST instead of RUNNING.
    """
    class ModelType(proto.Enum):
        r"""

        Attributes:
            MODEL_TYPE_UNSPECIFIED (0):
                No description available.
            MODEL_TYPE_DETECTION (1):
                No description available.
            MODEL_TYPE_SOT (2):
                No description available.
        """
        MODEL_TYPE_UNSPECIFIED = 0
        MODEL_TYPE_DETECTION = 1
        MODEL_TYPE_SOT = 2

    class State(proto.Enum):
        r"""Runtime state of a computer vision model.

        Attributes:
            STATE_UNSPECIFIED (0):
                State unknown / not reported.
            STATE_STOPPED (1):
                The model is not running.
            STATE_RUNNING (2):
                The model is running (detection models).
            STATE_IDLE (3):
                The SOT model is running with no target
                selected.
            STATE_TRACKING (4):
                The SOT model is actively tracking a target.
            STATE_LOST (5):
                The SOT model lost the target it was
                tracking.
        """
        STATE_UNSPECIFIED = 0
        """State unknown / not reported."""
        STATE_STOPPED = 1
        """The model is not running."""
        STATE_RUNNING = 2
        """The model is running (detection models)."""
        STATE_IDLE = 3
        """The SOT model is running with no target selected."""
        STATE_TRACKING = 4
        """The SOT model is actively tracking a target."""
        STATE_LOST = 5
        """The SOT model lost the target it was tracking."""

    name: str = proto.Field(
        proto.STRING,
        number=1,
    )
    type_: ModelType = proto.Field(
        proto.ENUM,
        number=2,
        enum=ModelType,
    )
    running: bool = proto.Field(
        proto.BOOL,
        number=3,
    )
    device: str = proto.Field(
        proto.STRING,
        number=4,
    )
    package_id: str = proto.Field(
        proto.STRING,
        number=5,
    )
    labels: MutableSequence[str] = proto.RepeatedField(
        proto.STRING,
        number=6,
    )
    state: State = proto.Field(
        proto.ENUM,
        number=7,
        enum=State,
    )


class CameraCalibration(proto.Message):
    r"""Camera intrinsic calibration (pinhole model with OpenCV distortion
    coefficients).

    All values are in pixels at the calibration resolution (image_width
    x image_height). When applying the calibration to an image of a
    different resolution, scale fx and cx by the width ratio and fy and
    cy by the height ratio; the distortion coefficients are resolution
    independent.

    Attributes:
        fx (float):
            Focal length x (pixels).
        fy (float):
            Focal length y (pixels).
        cx (float):
            Principal point x (pixels).
        cy (float):
            Principal point y (pixels).
        distortion_coefficients (MutableSequence[float]):
            OpenCV order: k1, k2, p1, p2, k3.
        image_width (int):
            Image width (pixels) the calibration was
            computed at.
        image_height (int):
            Image height (pixels) the calibration was
            computed at.
        is_default (bool):
            True when this is the built-in default, not a
            per-drone calibration.
    """

    fx: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    fy: float = proto.Field(
        proto.FLOAT,
        number=2,
    )
    cx: float = proto.Field(
        proto.FLOAT,
        number=3,
    )
    cy: float = proto.Field(
        proto.FLOAT,
        number=4,
    )
    distortion_coefficients: MutableSequence[float] = proto.RepeatedField(
        proto.FLOAT,
        number=5,
    )
    image_width: int = proto.Field(
        proto.UINT32,
        number=6,
    )
    image_height: int = proto.Field(
        proto.UINT32,
        number=7,
    )
    is_default: bool = proto.Field(
        proto.BOOL,
        number=8,
    )


class DroneInfo(proto.Message):
    r"""This message contains serial numbers and version information
    for internal components in the drone. Primarily used for
    diagnostics, or to determine the origin of a logfile.

    Attributes:
        blunux_version (str):
            Blunux version string.
        serial_number (bytes):
            Drone serial number.
        hardware_id (bytes):
            Main computer unique identifier.
        model (blueye.protocol.types.Model):
            Drone model.
        mb_serial (bytes):
            Motherboard serial number.
        bb_serial (bytes):
            Backbone serial number.
        ds_serial (bytes):
            Drone stack serial number.
        mb_uid (bytes):
            Motherboard unique identifier.
        bb_uid (bytes):
            Backbone unique identifier.
        gp (blueye.protocol.types.GuestPortInfo):
            Guest port information.
        depth_sensor (blueye.protocol.types.PressureSensorType):
            Type of depth sensor that is connected to the
            drone.
        cv_models (MutableSequence[blueye.protocol.types.CvModelInfo]):
            Installed computer vision models, including
            models that are not running.
        power_source (blueye.protocol.types.PowerSource):
            How the drone is powered.
        main_camera_calibration (blueye.protocol.types.CameraCalibration):
            Intrinsic calibration of the main camera.
            Unset when unknown.
        dive_number (int):
            Dive number, the counter at the end of the
            logfile name. 0 when unknown.
        log_name (str):
            Name of the dive logfile without extension (e.g.
            BYEDP070012_ea9ac92e040aa9d4_00231). Unlike dive_number it
            stays unique when the counter restarts, e.g. after the
            storage is replaced.
    """

    blunux_version: str = proto.Field(
        proto.STRING,
        number=1,
    )
    serial_number: bytes = proto.Field(
        proto.BYTES,
        number=2,
    )
    hardware_id: bytes = proto.Field(
        proto.BYTES,
        number=3,
    )
    model: 'Model' = proto.Field(
        proto.ENUM,
        number=4,
        enum='Model',
    )
    mb_serial: bytes = proto.Field(
        proto.BYTES,
        number=5,
    )
    bb_serial: bytes = proto.Field(
        proto.BYTES,
        number=6,
    )
    ds_serial: bytes = proto.Field(
        proto.BYTES,
        number=10,
    )
    mb_uid: bytes = proto.Field(
        proto.BYTES,
        number=7,
    )
    bb_uid: bytes = proto.Field(
        proto.BYTES,
        number=8,
    )
    gp: 'GuestPortInfo' = proto.Field(
        proto.MESSAGE,
        number=9,
        message='GuestPortInfo',
    )
    depth_sensor: 'PressureSensorType' = proto.Field(
        proto.ENUM,
        number=11,
        enum='PressureSensorType',
    )
    cv_models: MutableSequence['CvModelInfo'] = proto.RepeatedField(
        proto.MESSAGE,
        number=12,
        message='CvModelInfo',
    )
    power_source: 'PowerSource' = proto.Field(
        proto.ENUM,
        number=13,
        enum='PowerSource',
    )
    main_camera_calibration: 'CameraCalibration' = proto.Field(
        proto.MESSAGE,
        number=14,
        message='CameraCalibration',
    )
    dive_number: int = proto.Field(
        proto.UINT32,
        number=15,
    )
    log_name: str = proto.Field(
        proto.STRING,
        number=16,
    )


class ErrorFlags(proto.Message):
    r"""Known error states for the drone.

    Attributes:
        pmu_comm_ack (bool):
            Acknowledge message not received for a
            message published to internal micro controller.
        pmu_comm_stream (bool):
            Error in communication with internal micro
            controller.
        depth_read (bool):
            Error reading depth sensor value.
        depth_spike (bool):
            Sudden spike in value read from depth sensor.
        inner_pressure_read (bool):
            Error reading inner pressure of the drone.
        inner_pressure_spike (bool):
            Sudden spike in inner preassure.
        compass_calibration (bool):
            Compass needs calibration.
        tilt_calibration (bool):
            Error during calibration of tilt endpoints.
        gp1_read (bool):
            Guest port 1 read error.
        gp2_read (bool):
            Guest port 2 read error.
        gp3_read (bool):
            Guest port 3 read error.
        gp4_read (bool):
            Guest port 4 read error.
        gp5_read (bool):
            Guest port 5 read error.
        gp6_read (bool):
            Guest port 6 read error.
        gp1_not_flashed (bool):
            Guest port 1 not flashed.
        gp2_not_flashed (bool):
            Guest port 2 not flashed.
        gp3_not_flashed (bool):
            Guest port 3 not flashed.
        gp4_not_flashed (bool):
            Guest port 4 not flashed.
        gp5_not_flashed (bool):
            Guest port 5 not flashed.
        gp6_not_flashed (bool):
            Guest port 6 not flashed.
        gp1_unknown_device (bool):
            Unknown device on guest port 1.
        gp2_unknown_device (bool):
            Unknown device on guest port 2.
        gp3_unknown_device (bool):
            Unknown device on guest port 3.
        gp4_unknown_device (bool):
            Unknown device on guest port 4.
        gp5_unknown_device (bool):
            Unknown device on guest port 5.
        gp6_unknown_device (bool):
            Unknown device on guest port 6.
        gp1_device_connection (bool):
            Guest port 1 connection error.
        gp2_device_connection (bool):
            Guest port 2 connection error.
        gp3_device_connection (bool):
            Guest port 3 connection error.
        gp4_device_connection (bool):
            Guest port 4 connection error.
        gp5_device_connection (bool):
            Guest port 5 connection error.
        gp6_device_connection (bool):
            Guest port 6 connection error.
        gp1_device (bool):
            Guest port 1 device error.
        gp2_device (bool):
            Guest port 2 device error.
        gp3_device (bool):
            Guest port 3 device error.
        gp4_device (bool):
            Guest port 4 device error.
        gp5_device (bool):
            Guest port 5 device error.
        gp6_device (bool):
            Guest port 6 device error.
        gp1_incompatible_device (bool):
            Device on guest port 1 requires interfaces
            the port does not provide.
        gp2_incompatible_device (bool):
            Device on guest port 2 requires interfaces
            the port does not provide.
        gp3_incompatible_device (bool):
            Device on guest port 3 requires interfaces
            the port does not provide.
        gp4_incompatible_device (bool):
            Device on guest port 4 requires interfaces
            the port does not provide.
        gp5_incompatible_device (bool):
            Device on guest port 5 requires interfaces
            the port does not provide.
        gp6_incompatible_device (bool):
            Device on guest port 6 requires interfaces
            the port does not provide.
        drone_serial_not_set (bool):
            Drone serial number not set.
        drone_serial (bool):
            Drone serial number error.
        mb_eeprom_read (bool):
            MB eeprom read error.
        bb_eeprom_read (bool):
            BB eeprom read error.
        mb_eeprom_not_flashed (bool):
            MB eeprom not flashed.
        bb_eeprom_not_flashed (bool):
            BB eeprom not flashed.
        main_camera_connection (bool):
            We don't get buffers from the main camera.
        main_camera_firmware (bool):
            The main camera firmware is wrong.
        guestport_camera_connection (bool):
            We don't get buffers from the guestport
            camera.
        guestport_camera_firmware (bool):
            The guestport camera firmware is wrong.
        mb_serial (bool):
            MB serial number error.
        bb_serial (bool):
            BB serial number error.
        ds_serial (bool):
            DS serial number error.
        gp_current_read (bool):
            Error reading GP current.
        gp_current (bool):
            Max GP current exceeded.
        gp1_bat_current (bool):
            Max battery current exceeded on guest port 1.
        gp2_bat_current (bool):
            Max battery current exceeded on guest port 2.
        gp3_bat_current (bool):
            Max battery current exceeded on guest port 3.
        gp4_bat_current (bool):
            Max battery current exceeded on guest port 4.
        gp5_bat_current (bool):
            Max battery current exceeded on guest port 5.
        gp6_bat_current (bool):
            Max battery current exceeded on guest port 6.
        gp_24v_current (bool):
            Max 24V current exceeded on GP. Only present
            on X1/X3 (not X3 Ultra or X7).
        gp1_24v_current (bool):
            Max 24V current exceeded on guest port 1.
        gp2_24v_current (bool):
            Max 24V current exceeded on guest port 2.
        gp3_24v_current (bool):
            Max 24V current exceeded on guest port 3.
        gp4_24v_current (bool):
            Max 24V current exceeded on guest port 4.
        gp5_24v_current (bool):
            Max 24V current exceeded on guest port 5.
        gp6_24v_current (bool):
            Max 24V current exceeded on guest port 6.
        gp1_5v_current (bool):
            Max 5V current exceeded on guest port 1.
        gp2_5v_current (bool):
            Max 5V current exceeded on guest port 2.
        gp3_5v_current (bool):
            Max 5V current exceeded on guest port 3.
        gp4_5v_current (bool):
            Max 5V current exceeded on guest port 4.
        gp5_5v_current (bool):
            Max 5V current exceeded on guest port 5.
        gp6_5v_current (bool):
            Max 5V current exceeded on guest port 6.
        dvl_thermal_protection_mode (bool):
            DVL is in thermal protection mode.
        dvl_no_power (bool):
            GP protection has been triggered at boot or
            faulty DVL.
        dvl_protocol_unsupported (bool):
            DVL firmware speaks a protocol version Blunux
            does not support.
        usb_disconnect (bool):
            USB disconnect.
        video_urb_error (bool):
            Video URB error.
        hardware_not_supported (bool):
            Hardware not supported on current blunux
            version.
        imu_1 (bool):
            MPU 1 unavailable at observer startup.
        imu_2 (bool):
            MPU 2 unavailable at observer startup.
        imu_hp (bool):
            HP IMU unavailable on X3 Ultra or X7.
        imu_attitude (bool):
            No attitude source: manual body-frame control
            only.
    """

    pmu_comm_ack: bool = proto.Field(
        proto.BOOL,
        number=1,
    )
    pmu_comm_stream: bool = proto.Field(
        proto.BOOL,
        number=2,
    )
    depth_read: bool = proto.Field(
        proto.BOOL,
        number=3,
    )
    depth_spike: bool = proto.Field(
        proto.BOOL,
        number=4,
    )
    inner_pressure_read: bool = proto.Field(
        proto.BOOL,
        number=5,
    )
    inner_pressure_spike: bool = proto.Field(
        proto.BOOL,
        number=6,
    )
    compass_calibration: bool = proto.Field(
        proto.BOOL,
        number=7,
    )
    tilt_calibration: bool = proto.Field(
        proto.BOOL,
        number=8,
    )
    gp1_read: bool = proto.Field(
        proto.BOOL,
        number=9,
    )
    gp2_read: bool = proto.Field(
        proto.BOOL,
        number=10,
    )
    gp3_read: bool = proto.Field(
        proto.BOOL,
        number=11,
    )
    gp4_read: bool = proto.Field(
        proto.BOOL,
        number=48,
    )
    gp5_read: bool = proto.Field(
        proto.BOOL,
        number=49,
    )
    gp6_read: bool = proto.Field(
        proto.BOOL,
        number=50,
    )
    gp1_not_flashed: bool = proto.Field(
        proto.BOOL,
        number=12,
    )
    gp2_not_flashed: bool = proto.Field(
        proto.BOOL,
        number=13,
    )
    gp3_not_flashed: bool = proto.Field(
        proto.BOOL,
        number=14,
    )
    gp4_not_flashed: bool = proto.Field(
        proto.BOOL,
        number=51,
    )
    gp5_not_flashed: bool = proto.Field(
        proto.BOOL,
        number=52,
    )
    gp6_not_flashed: bool = proto.Field(
        proto.BOOL,
        number=53,
    )
    gp1_unknown_device: bool = proto.Field(
        proto.BOOL,
        number=15,
    )
    gp2_unknown_device: bool = proto.Field(
        proto.BOOL,
        number=16,
    )
    gp3_unknown_device: bool = proto.Field(
        proto.BOOL,
        number=17,
    )
    gp4_unknown_device: bool = proto.Field(
        proto.BOOL,
        number=54,
    )
    gp5_unknown_device: bool = proto.Field(
        proto.BOOL,
        number=55,
    )
    gp6_unknown_device: bool = proto.Field(
        proto.BOOL,
        number=56,
    )
    gp1_device_connection: bool = proto.Field(
        proto.BOOL,
        number=18,
    )
    gp2_device_connection: bool = proto.Field(
        proto.BOOL,
        number=19,
    )
    gp3_device_connection: bool = proto.Field(
        proto.BOOL,
        number=20,
    )
    gp4_device_connection: bool = proto.Field(
        proto.BOOL,
        number=57,
    )
    gp5_device_connection: bool = proto.Field(
        proto.BOOL,
        number=58,
    )
    gp6_device_connection: bool = proto.Field(
        proto.BOOL,
        number=59,
    )
    gp1_device: bool = proto.Field(
        proto.BOOL,
        number=21,
    )
    gp2_device: bool = proto.Field(
        proto.BOOL,
        number=22,
    )
    gp3_device: bool = proto.Field(
        proto.BOOL,
        number=23,
    )
    gp4_device: bool = proto.Field(
        proto.BOOL,
        number=60,
    )
    gp5_device: bool = proto.Field(
        proto.BOOL,
        number=61,
    )
    gp6_device: bool = proto.Field(
        proto.BOOL,
        number=62,
    )
    gp1_incompatible_device: bool = proto.Field(
        proto.BOOL,
        number=78,
    )
    gp2_incompatible_device: bool = proto.Field(
        proto.BOOL,
        number=79,
    )
    gp3_incompatible_device: bool = proto.Field(
        proto.BOOL,
        number=80,
    )
    gp4_incompatible_device: bool = proto.Field(
        proto.BOOL,
        number=81,
    )
    gp5_incompatible_device: bool = proto.Field(
        proto.BOOL,
        number=82,
    )
    gp6_incompatible_device: bool = proto.Field(
        proto.BOOL,
        number=83,
    )
    drone_serial_not_set: bool = proto.Field(
        proto.BOOL,
        number=24,
    )
    drone_serial: bool = proto.Field(
        proto.BOOL,
        number=25,
    )
    mb_eeprom_read: bool = proto.Field(
        proto.BOOL,
        number=26,
    )
    bb_eeprom_read: bool = proto.Field(
        proto.BOOL,
        number=27,
    )
    mb_eeprom_not_flashed: bool = proto.Field(
        proto.BOOL,
        number=28,
    )
    bb_eeprom_not_flashed: bool = proto.Field(
        proto.BOOL,
        number=29,
    )
    main_camera_connection: bool = proto.Field(
        proto.BOOL,
        number=30,
    )
    main_camera_firmware: bool = proto.Field(
        proto.BOOL,
        number=31,
    )
    guestport_camera_connection: bool = proto.Field(
        proto.BOOL,
        number=32,
    )
    guestport_camera_firmware: bool = proto.Field(
        proto.BOOL,
        number=33,
    )
    mb_serial: bool = proto.Field(
        proto.BOOL,
        number=34,
    )
    bb_serial: bool = proto.Field(
        proto.BOOL,
        number=35,
    )
    ds_serial: bool = proto.Field(
        proto.BOOL,
        number=36,
    )
    gp_current_read: bool = proto.Field(
        proto.BOOL,
        number=37,
    )
    gp_current: bool = proto.Field(
        proto.BOOL,
        number=38,
    )
    gp1_bat_current: bool = proto.Field(
        proto.BOOL,
        number=39,
    )
    gp2_bat_current: bool = proto.Field(
        proto.BOOL,
        number=40,
    )
    gp3_bat_current: bool = proto.Field(
        proto.BOOL,
        number=41,
    )
    gp4_bat_current: bool = proto.Field(
        proto.BOOL,
        number=63,
    )
    gp5_bat_current: bool = proto.Field(
        proto.BOOL,
        number=64,
    )
    gp6_bat_current: bool = proto.Field(
        proto.BOOL,
        number=65,
    )
    gp_24v_current: bool = proto.Field(
        proto.BOOL,
        number=42,
    )
    gp1_24v_current: bool = proto.Field(
        proto.BOOL,
        number=66,
    )
    gp2_24v_current: bool = proto.Field(
        proto.BOOL,
        number=67,
    )
    gp3_24v_current: bool = proto.Field(
        proto.BOOL,
        number=68,
    )
    gp4_24v_current: bool = proto.Field(
        proto.BOOL,
        number=69,
    )
    gp5_24v_current: bool = proto.Field(
        proto.BOOL,
        number=70,
    )
    gp6_24v_current: bool = proto.Field(
        proto.BOOL,
        number=71,
    )
    gp1_5v_current: bool = proto.Field(
        proto.BOOL,
        number=72,
    )
    gp2_5v_current: bool = proto.Field(
        proto.BOOL,
        number=73,
    )
    gp3_5v_current: bool = proto.Field(
        proto.BOOL,
        number=74,
    )
    gp4_5v_current: bool = proto.Field(
        proto.BOOL,
        number=75,
    )
    gp5_5v_current: bool = proto.Field(
        proto.BOOL,
        number=76,
    )
    gp6_5v_current: bool = proto.Field(
        proto.BOOL,
        number=77,
    )
    dvl_thermal_protection_mode: bool = proto.Field(
        proto.BOOL,
        number=43,
    )
    dvl_no_power: bool = proto.Field(
        proto.BOOL,
        number=44,
    )
    dvl_protocol_unsupported: bool = proto.Field(
        proto.BOOL,
        number=84,
    )
    usb_disconnect: bool = proto.Field(
        proto.BOOL,
        number=45,
    )
    video_urb_error: bool = proto.Field(
        proto.BOOL,
        number=46,
    )
    hardware_not_supported: bool = proto.Field(
        proto.BOOL,
        number=47,
    )
    imu_1: bool = proto.Field(
        proto.BOOL,
        number=85,
    )
    imu_2: bool = proto.Field(
        proto.BOOL,
        number=86,
    )
    imu_hp: bool = proto.Field(
        proto.BOOL,
        number=87,
    )
    imu_attitude: bool = proto.Field(
        proto.BOOL,
        number=88,
    )


class CameraParameters(proto.Message):
    r"""Camera parameters.

    Attributes:
        h264_bitrate (int):
            Bitrate of the h264 stream (bit/sec).
        mjpg_bitrate (int):
            Bitrate of the MJPG stream used for still
            pictures (bit/sec).
        exposure (int):
            Shutter speed (1/10000 \* s), -1 for automatic exposure.
        white_balance (int):
            White balance temp (Pioneer/Pro/X1/X3:
            2800..9300, Ultra: 2300..15000), -1 for auto.
        hue (int):
            Hue (-40..40), 0 as default. Only available
            on Pioneer/Pro/X1/X3.
        gain (float):
            Iso gain (0..1). Only available on
            Pioneer/Pro/X1/X3.
        brightness (int):
            Brightness (-10..10), 0 as default. Only
            available on Ultra
        contrast (int):
            Contrast (-50..50), 0 as default. Only
            available on Ultra.
        saturation (int):
            Saturation (0..50), 8 as default. Only
            available on Ultra.
        gamma (int):
            Gamma (4..79), 22 as default. Only available
            on Ultra.
        sharpness (int):
            Sharpness (-20..20), -20 as default. Only
            available on Ultra.
        backlight_compensation (int):
            Backlight compensation (-150..150), 10 as
            default. Only available on Ultra.
        denoise (int):
            Noise reduction (-20..20), -20 as default.
            Only available on Ultra.
        ehdr_enabled (bool):
            Enable eHDR mode. Default true. Only
            available on Ultra.
        ehdr_exposure_min_number (int):
            Minimum number of eHDR frames. (1..4),
            default 1. Only available on Ultra.
        ehdr_exposure_max_number (int):
            Maximum number of eHDR frames. (1..4),
            default 2. Only on Ultra. Setting larger than 2
            can reduce the framerate.
        resolution (blueye.protocol.types.Resolution):
            Stream, recording and image resolution
            (deprecated).
        stream_resolution (blueye.protocol.types.Resolution):
            Stream resolution.
        recording_resolution (blueye.protocol.types.Resolution):
            Recording and image resolution.
        streaming_protocol (blueye.protocol.types.StreamingProtocol):
            Streaming protocol.
        framerate (blueye.protocol.types.Framerate):
            Stream and recording framerate.
        camera (blueye.protocol.types.Camera):
            Which camera the parameters belong to.
        mtu_size (int):
            Network MTU (Maximum Transmission Unit) size
            for video streaming in bytes (68..65535). If 0
            or unset, the system will use a default of 1400.
            The Blueye App allows users to set values
            between 500 and 1460.
        recording_codec (blueye.protocol.types.RecordingCodec):
            Recording video codec. If unset, uses
            platform default.
        recording_bitrate (int):
            Recording bitrate in bits/sec. If 0 or unset,
            a default is computed based on resolution,
            framerate, and encoding. Set explicitly to
            override.
    """

    h264_bitrate: int = proto.Field(
        proto.INT32,
        number=1,
    )
    mjpg_bitrate: int = proto.Field(
        proto.INT32,
        number=2,
    )
    exposure: int = proto.Field(
        proto.INT32,
        number=3,
    )
    white_balance: int = proto.Field(
        proto.INT32,
        number=4,
    )
    hue: int = proto.Field(
        proto.INT32,
        number=5,
    )
    gain: float = proto.Field(
        proto.FLOAT,
        number=9,
    )
    brightness: int = proto.Field(
        proto.INT32,
        number=12,
    )
    contrast: int = proto.Field(
        proto.INT32,
        number=13,
    )
    saturation: int = proto.Field(
        proto.INT32,
        number=14,
    )
    gamma: int = proto.Field(
        proto.INT32,
        number=15,
    )
    sharpness: int = proto.Field(
        proto.INT32,
        number=16,
    )
    backlight_compensation: int = proto.Field(
        proto.INT32,
        number=17,
    )
    denoise: int = proto.Field(
        proto.INT32,
        number=18,
    )
    ehdr_enabled: bool = proto.Field(
        proto.BOOL,
        number=21,
    )
    ehdr_exposure_min_number: int = proto.Field(
        proto.INT32,
        number=22,
    )
    ehdr_exposure_max_number: int = proto.Field(
        proto.INT32,
        number=23,
    )
    resolution: 'Resolution' = proto.Field(
        proto.ENUM,
        number=6,
        enum='Resolution',
    )
    stream_resolution: 'Resolution' = proto.Field(
        proto.ENUM,
        number=10,
        enum='Resolution',
    )
    recording_resolution: 'Resolution' = proto.Field(
        proto.ENUM,
        number=11,
        enum='Resolution',
    )
    streaming_protocol: 'StreamingProtocol' = proto.Field(
        proto.ENUM,
        number=20,
        enum='StreamingProtocol',
    )
    framerate: 'Framerate' = proto.Field(
        proto.ENUM,
        number=7,
        enum='Framerate',
    )
    camera: 'Camera' = proto.Field(
        proto.ENUM,
        number=8,
        enum='Camera',
    )
    mtu_size: int = proto.Field(
        proto.UINT32,
        number=24,
    )
    recording_codec: 'RecordingCodec' = proto.Field(
        proto.ENUM,
        number=25,
        enum='RecordingCodec',
    )
    recording_bitrate: int = proto.Field(
        proto.INT32,
        number=26,
    )


class OverlayParameters(proto.Message):
    r"""Overlay parameters.

    All available parameters that can be used to configure telemetry
    overlay on video recordings.

    Attributes:
        temperature_enabled (bool):
            If temperature should be included.
        depth_enabled (bool):
            If depth should be included.
        heading_enabled (bool):
            If heading should be included.
        tilt_enabled (bool):
            If camera tilt angle should be included.
        thickness_enabled (bool):
            If camera tilt angle should be included.
        date_enabled (bool):
            If date should be included.
        distance_enabled (bool):
            If distance should be included.
        altitude_enabled (bool):
            If altitude should be included.
        cp_probe_enabled (bool):
            If cp-probe should be included.
        medusa_enabled (bool):
            If medusa measurement should be included.
        drone_location_enabled (bool):
            If the drone location coordinates should be
            included.
        logo_type (blueye.protocol.types.LogoType):
            Which logo should be used.
        depth_unit (blueye.protocol.types.DepthUnit):
            Which unit should be used for depth: Meter,
            Feet or None.
        temperature_unit (blueye.protocol.types.TemperatureUnit):
            Which unit should be used for temperature:
            Celsius or Fahrenheit.
        thickness_unit (blueye.protocol.types.ThicknessUnit):
            Which unit should be used for thickness:
            Millimeters or Inches.
        timezone_offset (int):
            Timezone offset from UTC (min).
        margin_width (int):
            Horizontal margins of text elements (px). Ignored when
            font_size is FONT_SIZE_UNSPECIFIED (Blunux >= 5.2).
        margin_height (int):
            Vertical margins of text elements (px). Ignored when
            font_size is FONT_SIZE_UNSPECIFIED (Blunux >= 5.2).
        font_size (blueye.protocol.types.FontSize):
            Font size of text elements. FONT_SIZE_UNSPECIFIED derives
            font size and margins from the recording resolution (Blunux
            >= 5.2). Older firmware defaults to 25px.
        title (str):
            Optional title.
        subtitle (str):
            Optional subtitle.
        date_format (str):
            Posix strftime format string for time stamp.
        shading (float):
            Pixel intensity to subtract from text
            background (0..1), 0: transparent, 1: black.
    """

    temperature_enabled: bool = proto.Field(
        proto.BOOL,
        number=1,
    )
    depth_enabled: bool = proto.Field(
        proto.BOOL,
        number=2,
    )
    heading_enabled: bool = proto.Field(
        proto.BOOL,
        number=3,
    )
    tilt_enabled: bool = proto.Field(
        proto.BOOL,
        number=4,
    )
    thickness_enabled: bool = proto.Field(
        proto.BOOL,
        number=18,
    )
    date_enabled: bool = proto.Field(
        proto.BOOL,
        number=5,
    )
    distance_enabled: bool = proto.Field(
        proto.BOOL,
        number=20,
    )
    altitude_enabled: bool = proto.Field(
        proto.BOOL,
        number=21,
    )
    cp_probe_enabled: bool = proto.Field(
        proto.BOOL,
        number=22,
    )
    medusa_enabled: bool = proto.Field(
        proto.BOOL,
        number=24,
    )
    drone_location_enabled: bool = proto.Field(
        proto.BOOL,
        number=23,
    )
    logo_type: 'LogoType' = proto.Field(
        proto.ENUM,
        number=6,
        enum='LogoType',
    )
    depth_unit: 'DepthUnit' = proto.Field(
        proto.ENUM,
        number=7,
        enum='DepthUnit',
    )
    temperature_unit: 'TemperatureUnit' = proto.Field(
        proto.ENUM,
        number=8,
        enum='TemperatureUnit',
    )
    thickness_unit: 'ThicknessUnit' = proto.Field(
        proto.ENUM,
        number=19,
        enum='ThicknessUnit',
    )
    timezone_offset: int = proto.Field(
        proto.INT32,
        number=9,
    )
    margin_width: int = proto.Field(
        proto.INT32,
        number=10,
    )
    margin_height: int = proto.Field(
        proto.INT32,
        number=11,
    )
    font_size: 'FontSize' = proto.Field(
        proto.ENUM,
        number=12,
        enum='FontSize',
    )
    title: str = proto.Field(
        proto.STRING,
        number=13,
    )
    subtitle: str = proto.Field(
        proto.STRING,
        number=14,
    )
    date_format: str = proto.Field(
        proto.STRING,
        number=16,
    )
    shading: float = proto.Field(
        proto.FLOAT,
        number=17,
    )


class NavigationSensorStatus(proto.Message):
    r"""Navigation sensor used in the position observer with validity
    state.

    Attributes:
        sensor_id (blueye.protocol.types.NavigationSensorID):
            Sensor id.
        is_valid (bool):
            Sensor validity.
        northing (float):
            Position from reset point (m).
        easting (float):
            Position from reset point (m).
        heading (float):
            Heading from sensor (-pi..pi).
        fom (float):
            Figure of merit.
        std (float):
            Standard deviation.
        global_position (blueye.protocol.types.LatLongPosition):
            Global position from sensor.
    """

    sensor_id: 'NavigationSensorID' = proto.Field(
        proto.ENUM,
        number=1,
        enum='NavigationSensorID',
    )
    is_valid: bool = proto.Field(
        proto.BOOL,
        number=2,
    )
    northing: float = proto.Field(
        proto.FLOAT,
        number=3,
    )
    easting: float = proto.Field(
        proto.FLOAT,
        number=4,
    )
    heading: float = proto.Field(
        proto.FLOAT,
        number=5,
    )
    fom: float = proto.Field(
        proto.FLOAT,
        number=6,
    )
    std: float = proto.Field(
        proto.FLOAT,
        number=7,
    )
    global_position: 'LatLongPosition' = proto.Field(
        proto.MESSAGE,
        number=8,
        message='LatLongPosition',
    )


class GnssSatellite(proto.Message):
    r"""Satellite tracked by the Blueye GNSS receiver.

    Attributes:
        constellation (blueye.protocol.types.GnssConstellation):
            Constellation the satellite belongs to.
        satellite_id (int):
            Satellite id within the constellation.
        snr (int):
            Carrier to noise ratio (dB-Hz).
        elevation (int):
            Elevation above the horizon (°, 0..90), or -1
            when the receiver did not report it.
        azimuth (int):
            Azimuth clockwise from true north (°,
            0..359), or -1 when the receiver did not report
            it.
        used_in_fix (bool):
            Whether GSA lists the satellite as used in the fix. Only
            meaningful if is_used_in_fix_valid.
    """

    constellation: 'GnssConstellation' = proto.Field(
        proto.ENUM,
        number=1,
        enum='GnssConstellation',
    )
    satellite_id: int = proto.Field(
        proto.UINT32,
        number=2,
    )
    snr: int = proto.Field(
        proto.UINT32,
        number=3,
    )
    elevation: int = proto.Field(
        proto.INT32,
        number=4,
    )
    azimuth: int = proto.Field(
        proto.INT32,
        number=5,
    )
    used_in_fix: bool = proto.Field(
        proto.BOOL,
        number=6,
    )


class GnssStatus(proto.Message):
    r"""Status of the onboard Blueye GNSS receiver and its driver.

    Attributes:
        receiver_connected (bool):
            True when the receiver is connected and
            producing NMEA sentences.
        fix_quality (int):
            NMEA GGA fix quality indicator (0 = no fix).
        is_valid (bool):
            True when the receiver reports a usable
            position fix.
        satellites_used (int):
            Number of satellites used in the position
            fix.
        satellites_tracked (int):
            Satellites in the satellites list: those with
            a signal in the latest GSV burst.
        satellites_in_view (int):
            Satellites predicted above the horizon, over
            all constellations; needs no signal.
        is_used_in_fix_valid (bool):
            True when GSA could be attributed to a constellation, making
            used_in_fix usable.
        fix_mode (blueye.protocol.types.GnssFixMode):
            Fix mode from GSA (2D/3D).
        hdop (float):
            Horizontal dilution of precision.
        pdop (float):
            Position (3D) dilution of precision, from
            GSA.
        vdop (float):
            Vertical dilution of precision, from GSA.
        global_position (blueye.protocol.types.LatLongPosition):
            Reported global position.
        altitude (float):
            Altitude above mean sea level (m), from GGA.
        stddev_latitude (float):
            Standard deviation of the latitude (m). Meaningless unless
            is_accuracy_valid.
        stddev_longitude (float):
            Standard deviation of the longitude (m). Meaningless unless
            is_accuracy_valid.
        stddev_altitude (float):
            Standard deviation of the altitude (m). Meaningless unless
            is_accuracy_valid.
        stddev_semi_major (float):
            Semi-major axis of the horizontal error
            ellipse (m).
        stddev_semi_minor (float):
            Semi-minor axis of the horizontal error
            ellipse (m).
        error_ellipse_orientation (float):
            Orientation of the semi-major axis, clockwise
            from true north (°).
        range_rms (float):
            RMS of the range residuals (m), from GST.
        is_accuracy_valid (bool):
            True once the receiver has reported a GST
            sentence to derive the deviations from.
        course_over_ground (float):
            Course over ground (°). Meaningless unless is_course_valid.
        is_course_valid (bool):
            True when the fix is valid and the receiver
            actually reported a course.
        speed_over_ground (float):
            Speed over ground (m/s).
        differential_age (float):
            Age of the differential corrections (s), or
            -1 without DGPS/RTK.
        differential_station (int):
            Id of the station supplying the differential
            corrections, or -1 when absent.
        baud_rate (int):
            Serial baud rate in use (bit/s).
        reconnect_count (int):
            Times the driver has reconnected to the
            receiver since boot.
        receive_error_count (int):
            Receive errors seen by the driver since boot.
        time_since_last_sentence (float):
            Time since the last NMEA sentence was
            received (s).
        satellites (MutableSequence[blueye.protocol.types.GnssSatellite]):
            Satellites currently tracked with signal
            strength.
    """

    receiver_connected: bool = proto.Field(
        proto.BOOL,
        number=1,
    )
    fix_quality: int = proto.Field(
        proto.UINT32,
        number=2,
    )
    is_valid: bool = proto.Field(
        proto.BOOL,
        number=3,
    )
    satellites_used: int = proto.Field(
        proto.UINT32,
        number=4,
    )
    satellites_tracked: int = proto.Field(
        proto.UINT32,
        number=5,
    )
    satellites_in_view: int = proto.Field(
        proto.UINT32,
        number=17,
    )
    is_used_in_fix_valid: bool = proto.Field(
        proto.BOOL,
        number=20,
    )
    fix_mode: 'GnssFixMode' = proto.Field(
        proto.ENUM,
        number=21,
        enum='GnssFixMode',
    )
    hdop: float = proto.Field(
        proto.FLOAT,
        number=6,
    )
    pdop: float = proto.Field(
        proto.FLOAT,
        number=22,
    )
    vdop: float = proto.Field(
        proto.FLOAT,
        number=23,
    )
    global_position: 'LatLongPosition' = proto.Field(
        proto.MESSAGE,
        number=7,
        message='LatLongPosition',
    )
    altitude: float = proto.Field(
        proto.FLOAT,
        number=24,
    )
    stddev_latitude: float = proto.Field(
        proto.FLOAT,
        number=8,
    )
    stddev_longitude: float = proto.Field(
        proto.FLOAT,
        number=9,
    )
    stddev_altitude: float = proto.Field(
        proto.FLOAT,
        number=25,
    )
    stddev_semi_major: float = proto.Field(
        proto.FLOAT,
        number=26,
    )
    stddev_semi_minor: float = proto.Field(
        proto.FLOAT,
        number=27,
    )
    error_ellipse_orientation: float = proto.Field(
        proto.FLOAT,
        number=28,
    )
    range_rms: float = proto.Field(
        proto.FLOAT,
        number=29,
    )
    is_accuracy_valid: bool = proto.Field(
        proto.BOOL,
        number=18,
    )
    course_over_ground: float = proto.Field(
        proto.FLOAT,
        number=10,
    )
    is_course_valid: bool = proto.Field(
        proto.BOOL,
        number=19,
    )
    speed_over_ground: float = proto.Field(
        proto.FLOAT,
        number=11,
    )
    differential_age: float = proto.Field(
        proto.FLOAT,
        number=30,
    )
    differential_station: int = proto.Field(
        proto.INT32,
        number=31,
    )
    baud_rate: int = proto.Field(
        proto.UINT32,
        number=12,
    )
    reconnect_count: int = proto.Field(
        proto.UINT32,
        number=13,
    )
    receive_error_count: int = proto.Field(
        proto.UINT32,
        number=14,
    )
    time_since_last_sentence: float = proto.Field(
        proto.FLOAT,
        number=15,
    )
    satellites: MutableSequence['GnssSatellite'] = proto.RepeatedField(
        proto.MESSAGE,
        number=16,
        message='GnssSatellite',
    )


class GuestPortDevice(proto.Message):
    r"""Information about a device connected to one of the guest
    ports.

    Attributes:
        device_id (blueye.protocol.types.GuestPortDeviceID):
            Blueye device identifier.
        manufacturer (str):
            Manufacturer name.
        name (str):
            Device name.
        serial_number (str):
            Serial number.
        depth_rating (float):
            Depth rating (m).
        required_blunux_version (str):
            Required Blunux version (x.y.z).
        detach_status (blueye.protocol.types.GuestPortDetachStatus):
            Detach status based on detection pin.
        required_capabilities (MutableSequence[blueye.protocol.types.GuestPortCapability]):
            Interfaces the device requires from the port.
        compatible_guest_ports (MutableSequence[blueye.protocol.types.GuestPortNumber]):
            Ports on this drone where the device is fully
            supported. Computed by the drone from the port
            capabilities and the device requirements.
    """

    device_id: 'GuestPortDeviceID' = proto.Field(
        proto.ENUM,
        number=1,
        enum='GuestPortDeviceID',
    )
    manufacturer: str = proto.Field(
        proto.STRING,
        number=2,
    )
    name: str = proto.Field(
        proto.STRING,
        number=3,
    )
    serial_number: str = proto.Field(
        proto.STRING,
        number=4,
    )
    depth_rating: float = proto.Field(
        proto.FLOAT,
        number=5,
    )
    required_blunux_version: str = proto.Field(
        proto.STRING,
        number=6,
    )
    detach_status: 'GuestPortDetachStatus' = proto.Field(
        proto.ENUM,
        number=7,
        enum='GuestPortDetachStatus',
    )
    required_capabilities: MutableSequence['GuestPortCapability'] = proto.RepeatedField(
        proto.ENUM,
        number=8,
        enum='GuestPortCapability',
    )
    compatible_guest_ports: MutableSequence['GuestPortNumber'] = proto.RepeatedField(
        proto.ENUM,
        number=9,
        enum='GuestPortNumber',
    )


class GuestPortDeviceList(proto.Message):
    r"""List of guest port devices.

    Attributes:
        devices (MutableSequence[blueye.protocol.types.GuestPortDevice]):
            List of guest port devices.
    """

    devices: MutableSequence['GuestPortDevice'] = proto.RepeatedField(
        proto.MESSAGE,
        number=1,
        message='GuestPortDevice',
    )


class GuestPortConnectorInfo(proto.Message):
    r"""GuestPort connector information.

    This message has `oneof`_ fields (mutually exclusive fields).
    For each oneof, at most one member field can be set at the same time.
    Setting any member of the oneof automatically clears all other
    members.

    .. _oneof: https://proto-plus-python.readthedocs.io/en/stable/fields.html#oneofs-mutually-exclusive-fields

    Attributes:
        device_list (blueye.protocol.types.GuestPortDeviceList):
            List of devices on this connector.

            This field is a member of `oneof`_ ``connected_device``.
        error (blueye.protocol.types.GuestPortError):
            Guest port connector error.

            This field is a member of `oneof`_ ``connected_device``.
        guest_port_number (blueye.protocol.types.GuestPortNumber):
            Guest port the connector is connected to.
        capabilities (MutableSequence[blueye.protocol.types.GuestPortCapability]):
            Interfaces this port provides.
    """

    device_list: 'GuestPortDeviceList' = proto.Field(
        proto.MESSAGE,
        number=1,
        oneof='connected_device',
        message='GuestPortDeviceList',
    )
    error: 'GuestPortError' = proto.Field(
        proto.ENUM,
        number=2,
        oneof='connected_device',
        enum='GuestPortError',
    )
    guest_port_number: 'GuestPortNumber' = proto.Field(
        proto.ENUM,
        number=3,
        enum='GuestPortNumber',
    )
    capabilities: MutableSequence['GuestPortCapability'] = proto.RepeatedField(
        proto.ENUM,
        number=4,
        enum='GuestPortCapability',
    )


class GuestPortInfo(proto.Message):
    r"""GuestPort information.

    Attributes:
        gp1 (blueye.protocol.types.GuestPortConnectorInfo):
            Information about guest port 1.
        gp2 (blueye.protocol.types.GuestPortConnectorInfo):
            Information about guest port 2.
        gp3 (blueye.protocol.types.GuestPortConnectorInfo):
            Information about guest port 3.
        gp4 (blueye.protocol.types.GuestPortConnectorInfo):
            Information about guest port 4.
        gp5 (blueye.protocol.types.GuestPortConnectorInfo):
            Information about guest port 5.
        gp6 (blueye.protocol.types.GuestPortConnectorInfo):
            Information about guest port 6.
    """

    gp1: 'GuestPortConnectorInfo' = proto.Field(
        proto.MESSAGE,
        number=1,
        message='GuestPortConnectorInfo',
    )
    gp2: 'GuestPortConnectorInfo' = proto.Field(
        proto.MESSAGE,
        number=2,
        message='GuestPortConnectorInfo',
    )
    gp3: 'GuestPortConnectorInfo' = proto.Field(
        proto.MESSAGE,
        number=3,
        message='GuestPortConnectorInfo',
    )
    gp4: 'GuestPortConnectorInfo' = proto.Field(
        proto.MESSAGE,
        number=4,
        message='GuestPortConnectorInfo',
    )
    gp5: 'GuestPortConnectorInfo' = proto.Field(
        proto.MESSAGE,
        number=5,
        message='GuestPortConnectorInfo',
    )
    gp6: 'GuestPortConnectorInfo' = proto.Field(
        proto.MESSAGE,
        number=6,
        message='GuestPortConnectorInfo',
    )


class GuestPortRestartInfo(proto.Message):
    r"""GuestPort restart information.

    Attributes:
        power_off_duration (float):
            Duration to keep the guest ports off (s).
    """

    power_off_duration: float = proto.Field(
        proto.DOUBLE,
        number=1,
    )


class ThicknessGauge(proto.Message):
    r"""Thickness measurement data from a Cygnus Thickness Gauge.

    Attributes:
        thickness_measurement (float):
            Thickness measurement of a steel plate.
        echo_count (int):
            Indicating the quality of the reading when
            invalid (0-3).
        sound_velocity (int):
            Speed of sound in the steel member (m/s).
        is_measurement_valid (bool):
            Indicating if the measurement is valid.
    """

    thickness_measurement: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    echo_count: int = proto.Field(
        proto.UINT32,
        number=2,
    )
    sound_velocity: int = proto.Field(
        proto.UINT32,
        number=3,
    )
    is_measurement_valid: bool = proto.Field(
        proto.BOOL,
        number=4,
    )


class CpProbe(proto.Message):
    r"""Reading from a Cathodic Protection Potential probe.

    Attributes:
        measurement (float):
            Potential measurement (V).
        is_measurement_valid (bool):
            Indicating if the measurement is valid.
    """

    measurement: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    is_measurement_valid: bool = proto.Field(
        proto.BOOL,
        number=2,
    )


class GenericServo(proto.Message):
    r"""Servo message used to represent the angle of the servo.

    Attributes:
        value (float):
            Servo value (0..1).
        guest_port_number (blueye.protocol.types.GuestPortNumber):
            Guest port the servo is on.
    """

    value: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    guest_port_number: 'GuestPortNumber' = proto.Field(
        proto.ENUM,
        number=2,
        enum='GuestPortNumber',
    )


class MultibeamServo(proto.Message):
    r"""Servo message used to represent the angle of the servo.

    Attributes:
        angle (float):
            Servo degrees (-30..30).
    """

    angle: float = proto.Field(
        proto.FLOAT,
        number=1,
    )


class GuestPortCurrent(proto.Message):
    r"""GuestPort current readings.

    Attributes:
        gp1_bat (float):
            Current on GP1 battery voltage (A).
        gp2_bat (float):
            Current on GP2 battery voltage (A).
        gp3_bat (float):
            Current on GP3 battery voltage (A).
        gp_24v (float):
            Current on common/input 24V supply (A). Only
            present on X1/X3 (not X3 Ultra or X7).
        gp4_bat (float):
            Current on GP4 battery voltage (A).
        gp5_bat (float):
            Current on GP5 battery voltage (A).
        gp6_bat (float):
            Current on GP6 battery voltage (A).
        gp1_24v (float):
            Current on GP1 24V supply (A).
        gp2_24v (float):
            Current on GP2 24V supply (A).
        gp3_24v (float):
            Current on GP3 24V supply (A).
        gp4_24v (float):
            Current on GP4 24V supply (A).
        gp5_24v (float):
            Current on GP5 24V supply (A).
        gp6_24v (float):
            Current on GP6 24V supply (A).
        gp1_5v (float):
            Current on GP1 5V supply (A).
        gp2_5v (float):
            Current on GP2 5V supply (A).
        gp3_5v (float):
            Current on GP3 5V supply (A).
        gp4_5v (float):
            Current on GP4 5V supply (A).
        gp5_5v (float):
            Current on GP5 5V supply (A).
        gp6_5v (float):
            Current on GP6 5V supply (A).
    """

    gp1_bat: float = proto.Field(
        proto.DOUBLE,
        number=1,
    )
    gp2_bat: float = proto.Field(
        proto.DOUBLE,
        number=2,
    )
    gp3_bat: float = proto.Field(
        proto.DOUBLE,
        number=3,
    )
    gp_24v: float = proto.Field(
        proto.DOUBLE,
        number=4,
    )
    gp4_bat: float = proto.Field(
        proto.DOUBLE,
        number=5,
    )
    gp5_bat: float = proto.Field(
        proto.DOUBLE,
        number=6,
    )
    gp6_bat: float = proto.Field(
        proto.DOUBLE,
        number=7,
    )
    gp1_24v: float = proto.Field(
        proto.DOUBLE,
        number=8,
    )
    gp2_24v: float = proto.Field(
        proto.DOUBLE,
        number=9,
    )
    gp3_24v: float = proto.Field(
        proto.DOUBLE,
        number=10,
    )
    gp4_24v: float = proto.Field(
        proto.DOUBLE,
        number=11,
    )
    gp5_24v: float = proto.Field(
        proto.DOUBLE,
        number=12,
    )
    gp6_24v: float = proto.Field(
        proto.DOUBLE,
        number=13,
    )
    gp1_5v: float = proto.Field(
        proto.DOUBLE,
        number=14,
    )
    gp2_5v: float = proto.Field(
        proto.DOUBLE,
        number=15,
    )
    gp3_5v: float = proto.Field(
        proto.DOUBLE,
        number=16,
    )
    gp4_5v: float = proto.Field(
        proto.DOUBLE,
        number=17,
    )
    gp5_5v: float = proto.Field(
        proto.DOUBLE,
        number=18,
    )
    gp6_5v: float = proto.Field(
        proto.DOUBLE,
        number=19,
    )


class Vector3(proto.Message):
    r"""Vector with 3 elements.

    Attributes:
        x (float):
            X-component.
        y (float):
            Y-component.
        z (float):
            Z-component.
    """

    x: float = proto.Field(
        proto.DOUBLE,
        number=1,
    )
    y: float = proto.Field(
        proto.DOUBLE,
        number=2,
    )
    z: float = proto.Field(
        proto.DOUBLE,
        number=3,
    )


class Imu(proto.Message):
    r"""Imu data in drone body frame.

    x - forward
    y - right
    z - down

    Attributes:
        accelerometer (blueye.protocol.types.Vector3):
            Acceleration (g).
        gyroscope (blueye.protocol.types.Vector3):
            Angular velocity (rad/s).
        magnetometer (blueye.protocol.types.Vector3):
            Magnetic field (μT).
        temperature (float):
            Temperature (°C).
    """

    accelerometer: 'Vector3' = proto.Field(
        proto.MESSAGE,
        number=1,
        message='Vector3',
    )
    gyroscope: 'Vector3' = proto.Field(
        proto.MESSAGE,
        number=2,
        message='Vector3',
    )
    magnetometer: 'Vector3' = proto.Field(
        proto.MESSAGE,
        number=3,
        message='Vector3',
    )
    temperature: float = proto.Field(
        proto.FLOAT,
        number=4,
    )


class CompassEmi(proto.Message):
    r"""Compass EMI compensation on an X3 Ultra.

    The board's own currents shift both magnetometers. The observer
    subtracts an offset predicted from the Jetson module's rail
    currents, the tilt and the compass temperature, relative to the
    conditions of the compass calibration. Imu1Tel and Imu2Tel stay
    raw: raw minus correction is the field the observer uses.

    Attributes:
        state (blueye.protocol.types.CompassEmi.State):
            State of the compensation.
        rail_currents (blueye.protocol.types.CompassEmi.RailCurrents):
            Rail currents; absent when they cannot be
            read.
        imu1_correction (blueye.protocol.types.Vector3):
            Subtracted from IMU 1's raw magnetometer
            (μT); absent unless active.
        imu2_correction (blueye.protocol.types.Vector3):
            Subtracted from IMU 2's raw magnetometer
            (μT); absent unless active.
        tilt_moving (bool):
            The compass counts as uncertain while the
            camera tilt moves.
    """
    class State(proto.Enum):
        r"""State of the compensation.

        Attributes:
            STATE_UNSPECIFIED (0):
                Unspecified.
            STATE_NO_MODEL (1):
                No model installed: the rail currents are
                reported, nothing is subtracted.
            STATE_NO_REFERENCE (2):
                A model, but no reference yet: calibrate the
                compass to start correcting.
            STATE_ACTIVE (3):
                Correcting.
        """
        STATE_UNSPECIFIED = 0
        """Unspecified."""
        STATE_NO_MODEL = 1
        """No model installed: the rail currents are reported, nothing
        is subtracted."""
        STATE_NO_REFERENCE = 2
        """A model, but no reference yet: calibrate the compass to start
        correcting."""
        STATE_ACTIVE = 3
        """Correcting."""

    class RailCurrents(proto.Message):
        r"""Current on the Jetson module's INA3221 rails.

        Attributes:
            vdd_in (float):
                Total input current, VDD_IN (A).
            cpu_gpu_cv (float):
                CPU, GPU and CV current, VDD_CPU_GPU_CV (A).
            soc (float):
                SoC current, VDD_SOC (A).
        """

        vdd_in: float = proto.Field(
            proto.FLOAT,
            number=1,
        )
        cpu_gpu_cv: float = proto.Field(
            proto.FLOAT,
            number=2,
        )
        soc: float = proto.Field(
            proto.FLOAT,
            number=3,
        )

    state: State = proto.Field(
        proto.ENUM,
        number=1,
        enum=State,
    )
    rail_currents: RailCurrents = proto.Field(
        proto.MESSAGE,
        number=2,
        message=RailCurrents,
    )
    imu1_correction: 'Vector3' = proto.Field(
        proto.MESSAGE,
        number=3,
        message='Vector3',
    )
    imu2_correction: 'Vector3' = proto.Field(
        proto.MESSAGE,
        number=4,
        message='Vector3',
    )
    tilt_moving: bool = proto.Field(
        proto.BOOL,
        number=5,
    )


class MedusaSpectrometerData(proto.Message):
    r"""Medusa gamma ray sensor spectrometer data.

    Attributes:
        drone_time (google.protobuf.timestamp_pb2.Timestamp):
            Time stamp when the data is received.
        sensor_time (google.protobuf.timestamp_pb2.Timestamp):
            Time stamp the sensor reports.
        realtime (float):
            Time the sensor actually measured (s).
        livetime (float):
            Time the measurement took (s).
        total (int):
            Total counts inside the spectrum.
        countrate (int):
            Counts per second inside the spectrum
            (rounded).
        cosmics (int):
            Detected counts above the last channel.
    """

    drone_time: timestamp_pb2.Timestamp = proto.Field(
        proto.MESSAGE,
        number=6,
        message=timestamp_pb2.Timestamp,
    )
    sensor_time: timestamp_pb2.Timestamp = proto.Field(
        proto.MESSAGE,
        number=7,
        message=timestamp_pb2.Timestamp,
    )
    realtime: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    livetime: float = proto.Field(
        proto.FLOAT,
        number=2,
    )
    total: int = proto.Field(
        proto.UINT32,
        number=3,
    )
    countrate: int = proto.Field(
        proto.UINT32,
        number=4,
    )
    cosmics: int = proto.Field(
        proto.UINT32,
        number=5,
    )


class MultibeamPing(proto.Message):
    r"""Multibeam sonar ping.

    Contains all the information for rendering a multibeam sonar
    frame.

    Attributes:
        range_ (float):
            Maximum range value (m).
        gain (float):
            Percentage of gain (0 to 1).
        frequency (float):
            Ping acoustic frequency (Hz).
        speed_of_sound_used (float):
            Speed of sound used by the sonar for range
            calculations (m/s).
        frequency_mode (blueye.protocol.types.MultibeamFrequencyMode):
            Frequency mode used by the sonar for this
            frame.
        number_of_ranges (int):
            Height of the ping image data.
        number_of_beams (int):
            Width of the ping image data.
        step (int):
            Size in bytes of each row in the ping data
            image.
        bearings (MutableSequence[float]):
            Bearing angle of each column of the sonar
            data in degrees. The sonar image is not sampled
            uniformly in the bearing direction.
        ping_data (bytes):
            Ping data (row major, 2D, grayscale image).
        device_id (blueye.protocol.types.GuestPortDeviceID):
            Device ID of the sonar.
        frame_generation_timestamp (google.protobuf.timestamp_pb2.Timestamp):
            Timestamp when the frame was generated.
        heading (float):
            Heading (°).
        pitch (float):
            Pitch (°).
        roll (float):
            Roll (°).
        temperature (float):
            External temperature (°C).
        pressure (float):
            External pressure (bar).
    """

    range_: float = proto.Field(
        proto.DOUBLE,
        number=1,
    )
    gain: float = proto.Field(
        proto.DOUBLE,
        number=2,
    )
    frequency: float = proto.Field(
        proto.DOUBLE,
        number=3,
    )
    speed_of_sound_used: float = proto.Field(
        proto.DOUBLE,
        number=4,
    )
    frequency_mode: 'MultibeamFrequencyMode' = proto.Field(
        proto.ENUM,
        number=5,
        enum='MultibeamFrequencyMode',
    )
    number_of_ranges: int = proto.Field(
        proto.UINT32,
        number=6,
    )
    number_of_beams: int = proto.Field(
        proto.UINT32,
        number=7,
    )
    step: int = proto.Field(
        proto.UINT32,
        number=8,
    )
    bearings: MutableSequence[float] = proto.RepeatedField(
        proto.FLOAT,
        number=9,
    )
    ping_data: bytes = proto.Field(
        proto.BYTES,
        number=10,
    )
    device_id: 'GuestPortDeviceID' = proto.Field(
        proto.ENUM,
        number=11,
        enum='GuestPortDeviceID',
    )
    frame_generation_timestamp: timestamp_pb2.Timestamp = proto.Field(
        proto.MESSAGE,
        number=12,
        message=timestamp_pb2.Timestamp,
    )
    heading: float = proto.Field(
        proto.DOUBLE,
        number=13,
    )
    pitch: float = proto.Field(
        proto.DOUBLE,
        number=14,
    )
    roll: float = proto.Field(
        proto.DOUBLE,
        number=15,
    )
    temperature: float = proto.Field(
        proto.DOUBLE,
        number=16,
    )
    pressure: float = proto.Field(
        proto.DOUBLE,
        number=17,
    )


class MultibeamConfig(proto.Message):
    r"""Configuration message for sonar devices.

    Attributes:
        frequency_mode (blueye.protocol.types.MultibeamFrequencyMode):
            Frequency mode used by the sonar if
            supported.
        ping_rate (blueye.protocol.types.MultibeamConfig.PingRate):
            Sets the maximum ping rate.
        gamma_correction (float):
            Gamma correction (0..1.0).
        gain_assist (bool):
            Enable gain assist.
        gain_boost (bool):
            Enable gain boost (only available on
            Blueprint devices).
        maximum_number_of_beams (blueye.protocol.types.MultibeamConfig.MaximumNumberOfBeams):
            Maximum number of beams. Used to throttle
            bandwidth.
        range_ (float):
            The range demand (m).
        gain (float):
            The gain demand (0..1).
        salinity (float):
            Set water salinity (ppt). Defaults to zero in
            fresh water.
        device_id (blueye.protocol.types.GuestPortDeviceID):
            Device ID of the sonar.
        bandwidth_limit (int):
            Network bandwidth limit (Mbit/s), applies
            only to Oculus devices.
    """
    class PingRate(proto.Enum):
        r"""Defines the desired ping rate to use when capturing sonar
        data.

        Attributes:
            PING_RATE_UNSPECIFIED (0):
                No description available.
            PING_RATE_NORMAL (1):
                10Hz max ping rate.
            PING_RATE_HIGH (2):
                15Hz max ping rate.
            PING_RATE_HIGHEST (3):
                40Hz max ping rate.
            PING_RATE_LOW (4):
                5Hz max ping rate.
            PING_RATE_LOWEST (5):
                2Hz max ping rate.
            PING_RATE_STANDBY (6):
                Disable ping.
        """
        PING_RATE_UNSPECIFIED = 0
        PING_RATE_NORMAL = 1
        """10Hz max ping rate."""
        PING_RATE_HIGH = 2
        """15Hz max ping rate."""
        PING_RATE_HIGHEST = 3
        """40Hz max ping rate."""
        PING_RATE_LOW = 4
        """5Hz max ping rate."""
        PING_RATE_LOWEST = 5
        """2Hz max ping rate."""
        PING_RATE_STANDBY = 6
        """Disable ping."""

    class MaximumNumberOfBeams(proto.Enum):
        r"""The maximum number of beams to use by the multibeam sonar.

        Attributes:
            MAXIMUM_NUMBER_OF_BEAMS_UNSPECIFIED (0):
                No description available.
            MAXIMUM_NUMBER_OF_BEAMS_MAX_128 (1):
                128 beams.
            MAXIMUM_NUMBER_OF_BEAMS_MAX_256 (2):
                256 beams.
            MAXIMUM_NUMBER_OF_BEAMS_MAX_512 (3):
                512 beams.
            MAXIMUM_NUMBER_OF_BEAMS_MAX_1024 (4):
                1024 beams.
        """
        MAXIMUM_NUMBER_OF_BEAMS_UNSPECIFIED = 0
        MAXIMUM_NUMBER_OF_BEAMS_MAX_128 = 1
        """128 beams."""
        MAXIMUM_NUMBER_OF_BEAMS_MAX_256 = 2
        """256 beams."""
        MAXIMUM_NUMBER_OF_BEAMS_MAX_512 = 3
        """512 beams."""
        MAXIMUM_NUMBER_OF_BEAMS_MAX_1024 = 4
        """1024 beams."""

    frequency_mode: 'MultibeamFrequencyMode' = proto.Field(
        proto.ENUM,
        number=1,
        enum='MultibeamFrequencyMode',
    )
    ping_rate: PingRate = proto.Field(
        proto.ENUM,
        number=2,
        enum=PingRate,
    )
    gamma_correction: float = proto.Field(
        proto.DOUBLE,
        number=3,
    )
    gain_assist: bool = proto.Field(
        proto.BOOL,
        number=4,
    )
    gain_boost: bool = proto.Field(
        proto.BOOL,
        number=11,
    )
    maximum_number_of_beams: MaximumNumberOfBeams = proto.Field(
        proto.ENUM,
        number=5,
        enum=MaximumNumberOfBeams,
    )
    range_: float = proto.Field(
        proto.DOUBLE,
        number=6,
    )
    gain: float = proto.Field(
        proto.DOUBLE,
        number=7,
    )
    salinity: float = proto.Field(
        proto.DOUBLE,
        number=8,
    )
    device_id: 'GuestPortDeviceID' = proto.Field(
        proto.ENUM,
        number=9,
        enum='GuestPortDeviceID',
    )
    bandwidth_limit: int = proto.Field(
        proto.UINT32,
        number=10,
    )


class MultibeamDiscovery(proto.Message):
    r"""Discovery message for multibeam sonar devices.

    Attributes:
        enabled (bool):
            If the sonar driver is enabled.
        ip (str):
            IP address of the sonar.
        mask (str):
            Subnet mask of the sonar.
        serial_number (str):
            Serial number of the sonar.
        fw_version (str):
            Firmware version of the sonar.
        connected_ip (str):
            IP address of the connected device.
        device_id (blueye.protocol.types.GuestPortDeviceID):
            Device ID of the sonar.
        error_flags (blueye.protocol.types.MultibeamErrorFlags):
            Error flags specific for the connected
            multibeam device.
    """

    enabled: bool = proto.Field(
        proto.BOOL,
        number=1,
    )
    ip: str = proto.Field(
        proto.STRING,
        number=2,
    )
    mask: str = proto.Field(
        proto.STRING,
        number=3,
    )
    serial_number: str = proto.Field(
        proto.STRING,
        number=4,
    )
    fw_version: str = proto.Field(
        proto.STRING,
        number=5,
    )
    connected_ip: str = proto.Field(
        proto.STRING,
        number=6,
    )
    device_id: 'GuestPortDeviceID' = proto.Field(
        proto.ENUM,
        number=7,
        enum='GuestPortDeviceID',
    )
    error_flags: 'MultibeamErrorFlags' = proto.Field(
        proto.MESSAGE,
        number=8,
        message='MultibeamErrorFlags',
    )


class MultibeamColorFilter(proto.Message):
    r"""Color filter used to render the multibeam sonar fan.

    The fan renderer maps each echo intensity (0..255) to a color
    through this lookup table. The drone keeps the last filter
    received in memory and applies it to the sonar RTSP stream;
    grayscale is used until one is set.

    Attributes:
        rgb (bytes):
            768 bytes: 256 consecutive R,G,B triplets,
            indexed by echo intensity.
    """

    rgb: bytes = proto.Field(
        proto.BYTES,
        number=1,
    )


class MultibeamErrorFlags(proto.Message):
    r"""Error flags for multibeam sonar devices.

    Attributes:
        connected_to_another_client (bool):
            If the sonar is captured by another client than the drone.
            The connected client IP is reported in connected_ip
            property.
        device_overheating (bool):
            If the multibeam is reporting to overheat.
        out_of_water (bool):
            If a TriTech multibeam is reporting to be out
            of water.
    """

    connected_to_another_client: bool = proto.Field(
        proto.BOOL,
        number=1,
    )
    device_overheating: bool = proto.Field(
        proto.BOOL,
        number=2,
    )
    out_of_water: bool = proto.Field(
        proto.BOOL,
        number=3,
    )


class MultibeamFrameOffset(proto.Message):
    r"""Frame offset for multibeam recordings index cache.

    Attributes:
        duration (google.protobuf.duration_pb2.Duration):
            Duration from the start of the recording.
        offset (int):
            Offset in bytes from the start of the file.
    """

    duration: duration_pb2.Duration = proto.Field(
        proto.MESSAGE,
        number=1,
        message=duration_pb2.Duration,
    )
    offset: int = proto.Field(
        proto.INT64,
        number=2,
    )


class MutltibeamRecordingIndex(proto.Message):
    r"""Multibeam recording index cache.

    Attributes:
        frame_offsets (MutableSequence[blueye.protocol.types.MultibeamFrameOffset]):
            List of frame offsets.
    """

    frame_offsets: MutableSequence['MultibeamFrameOffset'] = proto.RepeatedField(
        proto.MESSAGE,
        number=1,
        message='MultibeamFrameOffset',
    )


class PersistentStorageSettings(proto.Message):
    r"""PersistentStorageSettings defines settings for writing
    various types of data in the persistent storage on the drone.
    Some of the data is written during factory calibration (acc
    calibration), while other data is written during user
    calubration or during normal operation.

    Attributes:
        videos (bool):
            Indicates if videos should be written to the
            video partition.
        images (bool):
            Indicates if images should be written to the
            video partition.
        binlog (bool):
            Indicates if binary logs with telemetry data
            should be written to the data partition.
        multibeam (bool):
            Indicates if multibeam data should be written
            to the video partition.
        webserver_log (bool):
            Indicates if webserver logs should be written
            to the data partition.
        control_system_log (bool):
            Indicates if control system logs should be
            written to the data partition.
        gyro_calibration (bool):
            Indicates if gyro calibration data should be
            written to the data partition.
        compass_calibration (bool):
            Indicates if compass calibration data should
            be written to the data partition.
        acc_calibration (bool):
            Indicates if accelerometer calibration data
            should be written to the data partition.
    """

    videos: bool = proto.Field(
        proto.BOOL,
        number=1,
    )
    images: bool = proto.Field(
        proto.BOOL,
        number=2,
    )
    binlog: bool = proto.Field(
        proto.BOOL,
        number=3,
    )
    multibeam: bool = proto.Field(
        proto.BOOL,
        number=4,
    )
    webserver_log: bool = proto.Field(
        proto.BOOL,
        number=5,
    )
    control_system_log: bool = proto.Field(
        proto.BOOL,
        number=6,
    )
    gyro_calibration: bool = proto.Field(
        proto.BOOL,
        number=7,
    )
    compass_calibration: bool = proto.Field(
        proto.BOOL,
        number=8,
    )
    acc_calibration: bool = proto.Field(
        proto.BOOL,
        number=9,
    )


class CPUInfo(proto.Message):
    r"""CPU information (deprecated, use SystemPerformanceInfo
    instead).
    Contains information about the CPU load and memory usage of the
    drone.

    Attributes:
        cpu_load (float):
            CPU load (0..1).
        memory_bus_load (float):
            Memory bus load (0..1).
        main_queue_load (float):
            Main queue load (0..1).
        guestport_queue_load (float):
            Guestport queue load (0..1).
        comm_queue_load (float):
            Communication queue load (0..1).
    """

    cpu_load: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    memory_bus_load: float = proto.Field(
        proto.FLOAT,
        number=2,
    )
    main_queue_load: float = proto.Field(
        proto.FLOAT,
        number=3,
    )
    guestport_queue_load: float = proto.Field(
        proto.FLOAT,
        number=4,
    )
    comm_queue_load: float = proto.Field(
        proto.FLOAT,
        number=5,
    )


class CpuCoreLoad(proto.Message):
    r"""Per-core CPU utilization.

    Attributes:
        core_index (int):
            Core index (0-based).
        load (float):
            Core load (0..1).
        frequency_mhz (float):
            Current clock frequency (MHz).
    """

    core_index: int = proto.Field(
        proto.UINT32,
        number=1,
    )
    load: float = proto.Field(
        proto.FLOAT,
        number=2,
    )
    frequency_mhz: float = proto.Field(
        proto.FLOAT,
        number=3,
    )


class GpuInfo(proto.Message):
    r"""GPU utilization and status.

    Attributes:
        load (float):
            GPU load (0..1).
        frequency_mhz (float):
            Current GPU clock frequency (MHz).
    """

    load: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    frequency_mhz: float = proto.Field(
        proto.FLOAT,
        number=2,
    )


class DlaInfo(proto.Message):
    r"""Deep Learning Accelerator (DLA) utilization.

    Jetson Orin NX has two DLA engines used for inference offload.

    Attributes:
        engine_index (int):
            DLA engine index (0-based).
        load (float):
            DLA engine load (0..1).
        frequency_mhz (float):
            Core clock frequency (MHz). 0 when disabled.
        enabled (bool):
            True when the DLA engine is actively
            processing.
        falcon_frequency_mhz (float):
            Falcon microcontroller clock frequency (MHz).
            0 when disabled.
    """

    engine_index: int = proto.Field(
        proto.UINT32,
        number=1,
    )
    load: float = proto.Field(
        proto.FLOAT,
        number=2,
    )
    frequency_mhz: float = proto.Field(
        proto.FLOAT,
        number=3,
    )
    enabled: bool = proto.Field(
        proto.BOOL,
        number=4,
    )
    falcon_frequency_mhz: float = proto.Field(
        proto.FLOAT,
        number=5,
    )


class MemoryInfo(proto.Message):
    r"""System memory information.

    Attributes:
        total_bytes (int):
            Total RAM (bytes).
        used_bytes (int):
            Used RAM (bytes).
        cached_bytes (int):
            Cached RAM (bytes).
        bus_load (float):
            Memory bus utilization (0..1). i.MX only.
    """

    total_bytes: int = proto.Field(
        proto.UINT64,
        number=1,
    )
    used_bytes: int = proto.Field(
        proto.UINT64,
        number=2,
    )
    cached_bytes: int = proto.Field(
        proto.UINT64,
        number=3,
    )
    bus_load: float = proto.Field(
        proto.FLOAT,
        number=4,
    )


class ThermalZone(proto.Message):
    r"""Thermal zone reading.

    Attributes:
        zone (blueye.protocol.types.ThermalZoneId):
            Thermal zone identifier.
        temperature (float):
            Temperature (°C).
    """

    zone: 'ThermalZoneId' = proto.Field(
        proto.ENUM,
        number=1,
        enum='ThermalZoneId',
    )
    temperature: float = proto.Field(
        proto.FLOAT,
        number=2,
    )


class VideoCodecInfo(proto.Message):
    r"""Video codec engine status.

    Attributes:
        encoder_active (bool):
            Jetson only (NVENC/NVDEC/NVJPG/VIC devfreq).
        encoder_frequency_mhz (float):
            Video encoder clock frequency (MHz).
        decoder_active (bool):
            Video decoder (NVDEC) is active.
        decoder_frequency_mhz (float):
            Video decoder clock frequency (MHz).
        nvjpg_active (bool):
            JPEG engine (NVJPG) is active.
        nvjpg_frequency_mhz (float):
            JPEG engine clock frequency (MHz).
        vic_active (bool):
            Video Image Compositor (VIC) is active.
        vic_frequency_mhz (float):
            VIC clock frequency (MHz).
        vpu_active (bool):
            i.MX only (CODA VPU).
        vpu_frequency_mhz (float):
            VPU AXI clock frequency (MHz).
        vpu_codec_irq_count (int):
            Cumulative VPU_CODEC_IRQ count.
        vpu_jpg_irq_count (int):
            Cumulative VPU_JPG_IRQ count.
        encoder_load (float):
            Jetson only (host1x actmon engine
            utilization, 0..1).
        decoder_load (float):
            Video decoder (NVDEC) utilization (0..1).
        nvjpg_load (float):
            JPEG engine (NVJPG) utilization (0..1).
        vic_load (float):
            Video Image Compositor (VIC) utilization
            (0..1).
    """

    encoder_active: bool = proto.Field(
        proto.BOOL,
        number=1,
    )
    encoder_frequency_mhz: float = proto.Field(
        proto.FLOAT,
        number=2,
    )
    decoder_active: bool = proto.Field(
        proto.BOOL,
        number=3,
    )
    decoder_frequency_mhz: float = proto.Field(
        proto.FLOAT,
        number=4,
    )
    nvjpg_active: bool = proto.Field(
        proto.BOOL,
        number=5,
    )
    nvjpg_frequency_mhz: float = proto.Field(
        proto.FLOAT,
        number=6,
    )
    vic_active: bool = proto.Field(
        proto.BOOL,
        number=7,
    )
    vic_frequency_mhz: float = proto.Field(
        proto.FLOAT,
        number=8,
    )
    vpu_active: bool = proto.Field(
        proto.BOOL,
        number=9,
    )
    vpu_frequency_mhz: float = proto.Field(
        proto.FLOAT,
        number=10,
    )
    vpu_codec_irq_count: int = proto.Field(
        proto.UINT32,
        number=11,
    )
    vpu_jpg_irq_count: int = proto.Field(
        proto.UINT32,
        number=12,
    )
    encoder_load: float = proto.Field(
        proto.FLOAT,
        number=13,
    )
    decoder_load: float = proto.Field(
        proto.FLOAT,
        number=14,
    )
    nvjpg_load: float = proto.Field(
        proto.FLOAT,
        number=15,
    )
    vic_load: float = proto.Field(
        proto.FLOAT,
        number=16,
    )


class NvmeInfo(proto.Message):
    r"""NVMe SSD health, wear and identity (Jetson only; i.MX drones
    boot/store on an SD card and have no NVMe device, so this
    message is omitted there).

    Attributes:
        composite_temperature (float):
            Tier 1 — health & safety.
        critical_warning (int):
            NVMe critical-warning bitfield.
        percentage_used (int):
            Wear indicator (%, may exceed 100).
        available_spare (int):
            Remaining spare capacity (%).
        available_spare_threshold (int):
            Spare alarm threshold (%).
        media_errors (int):
            Uncorrected data-integrity errors.
        unsafe_shutdowns (int):
            Power-loss / unsafe shutdown count.
        warning_temp_time_min (int):
            Tier 2 — thermal throttling.
        critical_temp_time_min (int):
            Minutes above the critical temperature.
        thermal_mgmt_t1_trans_count (int):
            Times entered light throttling.
        thermal_mgmt_t2_trans_count (int):
            Times entered heavy throttling.
        thermal_mgmt_t1_total_time_s (int):
            Total seconds in light throttling.
        thermal_mgmt_t2_total_time_s (int):
            Total seconds in heavy throttling.
        data_units_written_bytes (int):
            Tier 3 — endurance / workload.
        data_units_read_bytes (int):
            Host data read (B).
        host_write_commands (int):
            Host write command count.
        host_read_commands (int):
            Host read command count.
        power_on_hours (int):
            Power-on hours.
        power_cycles (int):
            Power cycle count.
        controller_busy_time_min (int):
            Controller busy time (min).
        num_err_log_entries (int):
            Error-log entry count.
        model (str):
            Tier 4 — identity & capacity.
        serial (str):
            Drive serial number.
        firmware_rev (str):
            Firmware revision.
        capacity_bytes (int):
            Total drive capacity (B). Partition used/free
            is
    """

    composite_temperature: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    critical_warning: int = proto.Field(
        proto.UINT32,
        number=2,
    )
    percentage_used: int = proto.Field(
        proto.UINT32,
        number=3,
    )
    available_spare: int = proto.Field(
        proto.UINT32,
        number=4,
    )
    available_spare_threshold: int = proto.Field(
        proto.UINT32,
        number=5,
    )
    media_errors: int = proto.Field(
        proto.UINT64,
        number=6,
    )
    unsafe_shutdowns: int = proto.Field(
        proto.UINT64,
        number=7,
    )
    warning_temp_time_min: int = proto.Field(
        proto.UINT32,
        number=8,
    )
    critical_temp_time_min: int = proto.Field(
        proto.UINT32,
        number=9,
    )
    thermal_mgmt_t1_trans_count: int = proto.Field(
        proto.UINT32,
        number=10,
    )
    thermal_mgmt_t2_trans_count: int = proto.Field(
        proto.UINT32,
        number=11,
    )
    thermal_mgmt_t1_total_time_s: int = proto.Field(
        proto.UINT32,
        number=12,
    )
    thermal_mgmt_t2_total_time_s: int = proto.Field(
        proto.UINT32,
        number=13,
    )
    data_units_written_bytes: int = proto.Field(
        proto.UINT64,
        number=14,
    )
    data_units_read_bytes: int = proto.Field(
        proto.UINT64,
        number=15,
    )
    host_write_commands: int = proto.Field(
        proto.UINT64,
        number=16,
    )
    host_read_commands: int = proto.Field(
        proto.UINT64,
        number=17,
    )
    power_on_hours: int = proto.Field(
        proto.UINT64,
        number=18,
    )
    power_cycles: int = proto.Field(
        proto.UINT64,
        number=19,
    )
    controller_busy_time_min: int = proto.Field(
        proto.UINT64,
        number=20,
    )
    num_err_log_entries: int = proto.Field(
        proto.UINT64,
        number=21,
    )
    model: str = proto.Field(
        proto.STRING,
        number=22,
    )
    serial: str = proto.Field(
        proto.STRING,
        number=23,
    )
    firmware_rev: str = proto.Field(
        proto.STRING,
        number=24,
    )
    capacity_bytes: int = proto.Field(
        proto.UINT64,
        number=25,
    )


class SystemPerformanceInfo(proto.Message):
    r"""System performance information.

    Comprehensive performance metrics for the drone's compute
    platform. Covers CPU, GPU, DLA, memory, thermals, video codec
    utilization and NVMe SSD state. Fields not applicable to a
    platform are left at their zero/empty defaults.

    Attributes:
        cpu_cores (MutableSequence[blueye.protocol.types.CpuCoreLoad]):
            Per-core CPU utilization.
        cpu_utilization (float):
            Mean CPU utilization across all cores (0..1).
        gpu (blueye.protocol.types.GpuInfo):
            GPU utilization.
        dla_engines (MutableSequence[blueye.protocol.types.DlaInfo]):
            DLA engine utilization (Jetson only).
        memory (blueye.protocol.types.MemoryInfo):
            RAM usage.
        thermal_zones (MutableSequence[blueye.protocol.types.ThermalZone]):
            All thermal zone readings.
        video_codec (blueye.protocol.types.VideoCodecInfo):
            Video encoder/decoder status.
        main_queue_load (float):
            Main queue load (0..1).
        guestport_queue_load (float):
            Guestport queue load (0..1).
        comm_queue_load (float):
            Communication queue load (0..1).
        camera_queue_load (float):
            Camera queue load (0..1).
        overlay_queue_load (float):
            Overlay queue load (0..1).
        position_observer_queue_load (float):
            Position observer queue load (0..1).
        nvme (blueye.protocol.types.NvmeInfo):
            NVMe SSD health/identity (Jetson only).
    """

    cpu_cores: MutableSequence['CpuCoreLoad'] = proto.RepeatedField(
        proto.MESSAGE,
        number=1,
        message='CpuCoreLoad',
    )
    cpu_utilization: float = proto.Field(
        proto.FLOAT,
        number=2,
    )
    gpu: 'GpuInfo' = proto.Field(
        proto.MESSAGE,
        number=3,
        message='GpuInfo',
    )
    dla_engines: MutableSequence['DlaInfo'] = proto.RepeatedField(
        proto.MESSAGE,
        number=4,
        message='DlaInfo',
    )
    memory: 'MemoryInfo' = proto.Field(
        proto.MESSAGE,
        number=5,
        message='MemoryInfo',
    )
    thermal_zones: MutableSequence['ThermalZone'] = proto.RepeatedField(
        proto.MESSAGE,
        number=6,
        message='ThermalZone',
    )
    video_codec: 'VideoCodecInfo' = proto.Field(
        proto.MESSAGE,
        number=7,
        message='VideoCodecInfo',
    )
    main_queue_load: float = proto.Field(
        proto.FLOAT,
        number=8,
    )
    guestport_queue_load: float = proto.Field(
        proto.FLOAT,
        number=9,
    )
    comm_queue_load: float = proto.Field(
        proto.FLOAT,
        number=10,
    )
    camera_queue_load: float = proto.Field(
        proto.FLOAT,
        number=11,
    )
    overlay_queue_load: float = proto.Field(
        proto.FLOAT,
        number=12,
    )
    position_observer_queue_load: float = proto.Field(
        proto.FLOAT,
        number=13,
    )
    nvme: 'NvmeInfo' = proto.Field(
        proto.MESSAGE,
        number=14,
        message='NvmeInfo',
    )


class SurfaceUnitBatteryInfo(proto.Message):
    r"""Surface Unit battery information.

    This message is published by the Surface Unit, and re-published
    by the drone over the communication protocol.

    Attributes:
        status (blueye.protocol.types.SurfaceUnitBatteryInfo.ChargeStatus):
            Battery charge status.
        level (float):
            Battery level (0..1).
    """
    class ChargeStatus(proto.Enum):
        r"""

        Attributes:
            CHARGE_STATUS_UNSPECIFIED (0):
                No description available.
            CHARGE_STATUS_DISCHARGE (1):
                No description available.
            CHARGE_STATUS_CHARGE (2):
                No description available.
            CHARGE_STATUS_CHARGE_ERROR (3):
                No description available.
        """
        CHARGE_STATUS_UNSPECIFIED = 0
        CHARGE_STATUS_DISCHARGE = 1
        CHARGE_STATUS_CHARGE = 2
        CHARGE_STATUS_CHARGE_ERROR = 3

    status: ChargeStatus = proto.Field(
        proto.ENUM,
        number=1,
        enum=ChargeStatus,
    )
    level: float = proto.Field(
        proto.FLOAT,
        number=2,
    )


class SurfaceUnitVersionInfo(proto.Message):
    r"""Surface Unit version information.

    This message is published by the Surface Unit, and re-published
    by the drone over the communication protocol.

    Attributes:
        version (str):
            Surface Unit firmware version (x.y.z).
    """

    version: str = proto.Field(
        proto.STRING,
        number=1,
    )


class BoundingBox(proto.Message):
    r"""Bounding box for object detection.

    Coordinates are in pixels relative to the camera image, where
    (x, y) is the top-left corner of the bounding box.

    Attributes:
        x (int):
            Horizontal offset of the top-left corner
            (px).
        y (int):
            Vertical offset of the top-left corner (px).
        width (int):
            Width of the bounding box (px).
        height (int):
            Height of the bounding box (px).
    """

    x: int = proto.Field(
        proto.UINT32,
        number=1,
    )
    y: int = proto.Field(
        proto.UINT32,
        number=2,
    )
    width: int = proto.Field(
        proto.UINT32,
        number=3,
    )
    height: int = proto.Field(
        proto.UINT32,
        number=4,
    )


class SegmentationMask(proto.Message):
    r"""RLE-encoded binary segmentation mask with its own anchor box.

    The mask bitmap has dimensions (mask_width x mask_height) covering
    the mask_box region of the camera image. The counts field stores
    run-length encoded data as packed uint16 little-endian: alternating
    background/foreground pixel runs starting with background. Runs
    longer than 65535 pixels are split by inserting a zero-length run of
    the opposite class (e.g. 70000 becomes 65535, 0, 4465), so decoders
    need no special handling — a zero-length run just toggles the class.

    Scale the mask to mask_box, not to the detection's bounding_box: the
    bounding box may be smoothed by tracking, while mask_box is pinned
    to the raw detection position, so the mask stays on the actual
    object pixels.

    Attributes:
        mask_width (int):
            Width of the RLE bitmap.
        mask_height (int):
            Height of the RLE bitmap.
        counts (bytes):
            RLE counts as packed uint16 little-endian.
        mask_box (blueye.protocol.types.BoundingBox):
            Image region the mask bitmap covers (raw
            detection position, never smoothed).
    """

    mask_width: int = proto.Field(
        proto.UINT32,
        number=1,
    )
    mask_height: int = proto.Field(
        proto.UINT32,
        number=2,
    )
    counts: bytes = proto.Field(
        proto.BYTES,
        number=3,
    )
    mask_box: 'BoundingBox' = proto.Field(
        proto.MESSAGE,
        number=4,
        message='BoundingBox',
    )


class ObjectDetection(proto.Message):
    r"""A single object detection from a computer vision model.

    Attributes:
        bounding_box (blueye.protocol.types.BoundingBox):
            Bounding box of the detected object (may be
            smoothed by tracking).
        confidence (float):
            Detection confidence score (0..1).
        class_id (int):
            Numeric class identifier from the model.
        class_name (str):
            Human-readable class name.
        tracking_id (int):
            Unique ID for tracking the same object across
            frames.
        mask (blueye.protocol.types.SegmentationMask):
            Instance segmentation mask (absent if model
            has no segmentation).
    """

    bounding_box: 'BoundingBox' = proto.Field(
        proto.MESSAGE,
        number=1,
        message='BoundingBox',
    )
    confidence: float = proto.Field(
        proto.FLOAT,
        number=2,
    )
    class_id: int = proto.Field(
        proto.UINT32,
        number=3,
    )
    class_name: str = proto.Field(
        proto.STRING,
        number=4,
    )
    tracking_id: int = proto.Field(
        proto.UINT32,
        number=5,
    )
    mask: 'SegmentationMask' = proto.Field(
        proto.MESSAGE,
        number=6,
        message='SegmentationMask',
    )


class ModelDetections(proto.Message):
    r"""A list of object detections from a single model for a single video
    frame.

    frame_id matches detections to the exact frame of a recording. The
    video pipeline on the X3 Ultra assigns an id to each camera frame
    once, passes it to the computer vision models and the recorder, and
    writes it into the recorded video. An id is never reused within one
    boot of the drone, and stays below 2^53, so it is exact as a
    JavaScript number. The models do not process every frame, so the ids
    of successive results can skip.

    Recorded video carries the id in a user_data_unregistered SEI
    message (payload type 5), one per access unit, placed before the
    first slice: NAL unit type 6 in H.264 and PREFIX_SEI_NUT (type 39)
    in H.265. The payload is 32 bytes, counted after the emulation
    prevention bytes are removed:

    -  Bytes 0-15: UUID 6b1e2f0c-935d-4a8e-b17a-52d40e3c91f6, in the
       byte order written.
    -  Bytes 16-23: frame_id, uint64 big-endian.
    -  Bytes 24-31: capture time of the frame in CLOCK_MONOTONIC on the
       drone (ns), uint64 big-endian, 0 if unknown.

    A frame that the recorder repeats to keep the frame rate carries the
    id of the frame it repeats. Re-encoding the video drops the SEI, so
    only the original recording carries the ids.

    Attributes:
        detections (MutableSequence[blueye.protocol.types.ObjectDetection]):
            List of detections in the frame.
        camera (blueye.protocol.types.Camera):
            Which camera the detections are from.
        image_width (int):
            Width of the source image (px).
        image_height (int):
            Height of the source image (px).
        model_name (str):
            Name of the computer vision model that
            produced the detections.
        frame_id (int):
            Id of the camera frame the detections were
            computed from, 0 if unknown. Matches the frame
            id embedded in recorded video; the message
            description gives the format.
    """

    detections: MutableSequence['ObjectDetection'] = proto.RepeatedField(
        proto.MESSAGE,
        number=1,
        message='ObjectDetection',
    )
    camera: 'Camera' = proto.Field(
        proto.ENUM,
        number=2,
        enum='Camera',
    )
    image_width: int = proto.Field(
        proto.UINT32,
        number=3,
    )
    image_height: int = proto.Field(
        proto.UINT32,
        number=4,
    )
    model_name: str = proto.Field(
        proto.STRING,
        number=5,
    )
    frame_id: int = proto.Field(
        proto.UINT64,
        number=6,
    )


class FilterMessage(proto.Message):
    r"""Generic filter settings.

    Attributes:
        enabled (bool):
            If the filter is enabled.
        intensity (float):
            Intensity of the filter (0..1).
    """

    enabled: bool = proto.Field(
        proto.BOOL,
        number=1,
    )
    intensity: float = proto.Field(
        proto.FLOAT,
        number=2,
    )


class MarineSnowFilterFrames(proto.Message):
    r"""Frames that the marine snow filter compares each frame with.

    Attributes:
        past_frames (int):
            Past frames to compare with (1..4).
        future_frames (int):
            Future frames to compare with (0..2). Each
            one delays the video by 33 to 40 ms.
    """

    past_frames: int = proto.Field(
        proto.UINT32,
        number=1,
    )
    future_frames: int = proto.Field(
        proto.UINT32,
        number=2,
    )


class CameraPanTiltZoom(proto.Message):
    r"""Digital pan, tilt, and zoom state for the main camera.

    Only supported on X3 Ultra. Controls digital (not mechanical)
    zoom.

    Attributes:
        pan (float):
            Horizontal pan (-1.0..1.0), where 0.0 is
            center.
        tilt (float):
            Vertical tilt (-1.0..1.0), where 0.0 is
            center.
        zoom (float):
            Zoom level (0.0..1.0), where 0.0 is no zoom
            and 1.0 is maximum zoom.
    """

    pan: float = proto.Field(
        proto.FLOAT,
        number=1,
    )
    tilt: float = proto.Field(
        proto.FLOAT,
        number=2,
    )
    zoom: float = proto.Field(
        proto.FLOAT,
        number=3,
    )


class OperatorInfo(proto.Message):
    r"""Information about the operator controlling the drone.

    Used to identify who started a dive, for reporting and when
    importing dives to Blueye Cloud.

    Attributes:
        name (str):
            Full name of the operator.
        email (str):
            E-mail address of the operator.
    """

    name: str = proto.Field(
        proto.STRING,
        number=1,
    )
    email: str = proto.Field(
        proto.STRING,
        number=2,
    )


class SotState(proto.Message):
    r"""Single-object tracking (SOT) state reported by the computer vision
    pipeline.

    The velocity fields are Kalman filter estimates expressed in the CV
    frame coordinate space (image_width x image_height pixels).

    Attributes:
        state (blueye.protocol.types.SotState.State):
            Current tracking state.
        bounding_box (blueye.protocol.types.BoundingBox):
            Current tracked bounding box (valid when
            TRACKING).
        image_width (int):
            Width of the source frame in pixels.
        image_height (int):
            Height of the source frame in pixels.
        confidence (float):
            Tracker confidence of the last model update
            (0..1). 0 while coasting and when LOST.
        vx (float):
            Kalman velocity estimate of the bounding box
            centre, horizontal (px/s).
        vy (float):
            Kalman velocity estimate of the bounding box
            centre, vertical (px/s).
        vs (float):
            Kalman rate of change of the bounding box area, width \*
            height (px²/s).
        vr (float):
            Kalman rate of change of the bounding box
            aspect ratio, width / height (1/s).
        frame_id (int):
            Id of the camera frame the state was computed
            from, 0 if unknown. Matches the frame id
            embedded in recorded video; ModelDetections
            describes the format.
    """
    class State(proto.Enum):
        r"""Current state of the SOT tracker.

        Attributes:
            STATE_UNSPECIFIED (0):
                Unspecified state.
            STATE_IDLE (1):
                No target selected, waiting for a target
                bounding box.
            STATE_TRACKING (2):
                Actively tracking a target.
            STATE_LOST (3):
                Target was lost (tracker failed to follow the
                object).
        """
        STATE_UNSPECIFIED = 0
        """Unspecified state."""
        STATE_IDLE = 1
        """No target selected, waiting for a target bounding box."""
        STATE_TRACKING = 2
        """Actively tracking a target."""
        STATE_LOST = 3
        """Target was lost (tracker failed to follow the object)."""

    state: State = proto.Field(
        proto.ENUM,
        number=1,
        enum=State,
    )
    bounding_box: 'BoundingBox' = proto.Field(
        proto.MESSAGE,
        number=2,
        message='BoundingBox',
    )
    image_width: int = proto.Field(
        proto.UINT32,
        number=3,
    )
    image_height: int = proto.Field(
        proto.UINT32,
        number=4,
    )
    confidence: float = proto.Field(
        proto.FLOAT,
        number=5,
    )
    vx: float = proto.Field(
        proto.FLOAT,
        number=6,
    )
    vy: float = proto.Field(
        proto.FLOAT,
        number=7,
    )
    vs: float = proto.Field(
        proto.FLOAT,
        number=8,
    )
    vr: float = proto.Field(
        proto.FLOAT,
        number=9,
    )
    frame_id: int = proto.Field(
        proto.UINT64,
        number=10,
    )


class Annotation(proto.Message):
    r"""A single annotation added during a dive, e.g. by a diver tapping a
    type in the app command palette, or emitted by the drone itself.

    Self-contained: it carries the type's display fields
    (name/icon/color) inline, so the drone, any connected client, and
    the dive logfile can render it without a separate catalog. The app
    keeps the full catalog locally (synced from Blueye Cloud) to drive
    its palette, but only complete annotations go over the wire.
    type_slug lets Blueye Cloud correlate the annotation to its type on
    import.

    The drone owns the timestamp: when this is logged the enclosing
    BinlogRecord carries the time, like any other sample, so there is no
    time field here.

    Attributes:
        type_slug (str):
            Stable type id for grouping / Cloud
            correlation. Empty for a free-form annotation.
        type_name (str):
            Type display name, e.g. "Hazard". Snapshot of
            the type at creation time.
        type_icon (str):
            Font Awesome solid icon name, kebab-case
            (e.g. "triangle-exclamation").
        type_color (str):
            Type color, RGB hex incl. leading '#', 7
            chars (e.g. "#DC2626").
        title (str):
            Optional annotation title; Cloud falls back to type_name if
            empty. Max 200 chars.
        body (str):
            Optional free-form note. Unbounded.
        duration (google.protobuf.duration_pb2.Duration):
            Optional span; omit for a point-in-time
            marker.
        source (blueye.protocol.types.AnnotationSource):
            Origin of the annotation; the app sets APP,
            the drone sets DRONE for its own.
    """

    type_slug: str = proto.Field(
        proto.STRING,
        number=1,
    )
    type_name: str = proto.Field(
        proto.STRING,
        number=2,
    )
    type_icon: str = proto.Field(
        proto.STRING,
        number=3,
    )
    type_color: str = proto.Field(
        proto.STRING,
        number=4,
    )
    title: str = proto.Field(
        proto.STRING,
        number=5,
    )
    body: str = proto.Field(
        proto.STRING,
        number=6,
    )
    duration: duration_pb2.Duration = proto.Field(
        proto.MESSAGE,
        number=7,
        message=duration_pb2.Duration,
    )
    source: 'AnnotationSource' = proto.Field(
        proto.ENUM,
        number=8,
        enum='AnnotationSource',
    )


class Quaternion(proto.Message):
    r"""Unit quaternion describing a rotation (Hamilton convention: w
    + xi + yj + zk).
    Where it is a body's orientation, it rotates vectors from the
    body's frame to the frame the body is placed in.

    Attributes:
        x (float):
            X-component of the vector part.
        y (float):
            Y-component of the vector part.
        z (float):
            Z-component of the vector part.
        w (float):
            Scalar part.
    """

    x: float = proto.Field(
        proto.DOUBLE,
        number=1,
    )
    y: float = proto.Field(
        proto.DOUBLE,
        number=2,
    )
    z: float = proto.Field(
        proto.DOUBLE,
        number=3,
    )
    w: float = proto.Field(
        proto.DOUBLE,
        number=4,
    )


class PointCloud(proto.Message):
    r"""Points packed for use as typed arrays without decoding them one by
    one.

    The frame the positions are in is the one the enclosing message
    names.

    count says how many points the bytes hold: positions is exactly
    count \* 12 bytes, and intensities either empty or count bytes. A
    cloud whose bytes disagree with count is malformed, and is not used.

    Attributes:
        count (int):
            Number of points.
        positions (bytes):
            count x, y, z triplets of little-endian
            float32 (m): 12 bytes per point.
        intensities (bytes):
            count signal strengths, one byte each (0 to
            255), or empty when unknown.
    """

    count: int = proto.Field(
        proto.UINT32,
        number=1,
    )
    positions: bytes = proto.Field(
        proto.BYTES,
        number=2,
    )
    intensities: bytes = proto.Field(
        proto.BYTES,
        number=3,
    )


__all__ = tuple(sorted(__protobuf__.manifest))
