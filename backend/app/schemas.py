from datetime import date, time

from pydantic import BaseModel, ConfigDict


class TripBase(BaseModel):
    trip_date: date | None = None
    trip_start_time_local: time | None = None
    truck_id: str | None = None
    truck_type: str | None = None
    engine_displacement_cc: int | None = None
    truck_age_years: int | None = None
    max_payload_kg: float | None = None
    driver_id: str | None = None
    driver_experience_years: int | None = None
    driver_style: str | None = None
    route_id: str | None = None
    origin_city: str | None = None
    origin_state: str | None = None
    destination_city: str | None = None
    destination_state: str | None = None
    planned_distance_km: float | None = None
    road_type: str | None = None
    terrain_type: str | None = None
    average_road_grade_pct: float | None = None
    planned_average_speed_kmh: float | None = None
    planned_duration_hours: float | None = None
    cargo_weight_kg: float | None = None
    payload_utilization_pct: float | None = None
    traffic_level_forecast: str | None = None
    weather_forecast: str | None = None
    temperature_forecast_c: float | None = None
    wind_speed_forecast_kmh: float | None = None
    precipitation_probability: float | None = None
    diesel_price_usd_per_liter: float | None = None
    fuel_consumed_liters: float | None = None
    fuel_cost_usd: float | None = None
    fuel_efficiency_l_per_100km: float | None = None
    actual_distance_km: float | None = None
    actual_average_speed_kmh: float | None = None
    actual_trip_duration_hours: float | None = None
    idle_time_minutes: float | None = None
    average_engine_rpm: int | None = None
    average_engine_temperature_c: float | None = None
    odometer_start_km: float | None = None
    odometer_end_km: float | None = None
    average_tire_pressure_psi: float | None = None
    fuel_tank_capacity_liters: float | None = None
    fuel_level_start_liters: float | None = None
    refueled_liters_during_trip: float | None = None
    refueling_stop_count: int | None = None
    fuel_level_end_liters: float | None = None
    days_since_last_service: int | None = None
    engine_fault_code_count: int | None = None
    brake_events_per_100km: float | None = None
    gps_signal_quality: str | None = None
    stop_count_during_trip: int | None = None


class TripCreate(TripBase):
    trip_id: str


class TripResponse(TripBase):
    trip_id: str

    model_config = ConfigDict(from_attributes=True)
