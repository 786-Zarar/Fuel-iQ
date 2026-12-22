from sqlalchemy import Column, Date, Float, Integer, String, Time

from backend.app.db.database import Base


class Trip(Base):
    __tablename__ = "trips"

    trip_id = Column(String(20), primary_key=True, index=True)
    trip_date = Column(Date)
    trip_start_time_local = Column(Time)

    truck_id = Column(String(20))
    truck_type = Column(String(80))
    engine_displacement_cc = Column(Integer)
    truck_age_years = Column(Integer)
    max_payload_kg = Column(Float)

    driver_id = Column(String(20))
    driver_experience_years = Column(Integer)
    driver_style = Column(String(30))

    route_id = Column(String(20))
    origin_city = Column(String(80))
    origin_state = Column(String(10))
    destination_city = Column(String(80))
    destination_state = Column(String(10))

    planned_distance_km = Column(Float)
    road_type = Column(String(50))
    terrain_type = Column(String(50))
    average_road_grade_pct = Column(Float)
    planned_average_speed_kmh = Column(Float)
    planned_duration_hours = Column(Float)

    cargo_weight_kg = Column(Float)
    payload_utilization_pct = Column(Float)
    traffic_level_forecast = Column(String(30))
    weather_forecast = Column(String(50))
    temperature_forecast_c = Column(Float)
    wind_speed_forecast_kmh = Column(Float)
    precipitation_probability = Column(Float)

    diesel_price_usd_per_liter = Column(Float)
    fuel_consumed_liters = Column(Float)
    fuel_cost_usd = Column(Float)
    fuel_efficiency_l_per_100km = Column(Float)

    actual_distance_km = Column(Float)
    actual_average_speed_kmh = Column(Float)
    actual_trip_duration_hours = Column(Float)
    idle_time_minutes = Column(Float)

    average_engine_rpm = Column(Integer)
    average_engine_temperature_c = Column(Float)
    odometer_start_km = Column(Float)
    odometer_end_km = Column(Float)
    average_tire_pressure_psi = Column(Float)

    fuel_tank_capacity_liters = Column(Float)
    fuel_level_start_liters = Column(Float)
    refueled_liters_during_trip = Column(Float)
    refueling_stop_count = Column(Integer)
    fuel_level_end_liters = Column(Float)

    days_since_last_service = Column(Integer)
    engine_fault_code_count = Column(Integer)
    brake_events_per_100km = Column(Float)
    gps_signal_quality = Column(String(30))
    stop_count_during_trip = Column(Integer)
