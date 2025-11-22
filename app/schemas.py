from typing import List, Optional
from pydantic import BaseModel

class UserRegister(BaseModel):
    username: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"

class CustomerIn(BaseModel):
    code: str
    name: str
    contact: Optional[str] = None
    type: Optional[str] = None
    hours: Optional[str] = None
    note: Optional[str] = None
    addr: Optional[str] = None
    lat: float
    lng: float

class CustomerOut(CustomerIn):
    id: int

class VehicleIn(BaseModel):
    plate: str
    type: Optional[str] = None
    capW: float = 0
    capV: float = 0
    owner: Optional[str] = None
    costPerKm: float = 0
    status: str = "ready"

class VehicleOut(VehicleIn):
    id: int

class PlanLineIn(BaseModel):
    customer_code: str
    w: float  # น้ำหนัก (ตัน)
    v: float  # ปริมาตร (ลบ.ม.)
    mat: Optional[str] = None
    product_code: Optional[str] = None  # รหัสสินค้า
    quantity: Optional[float] = None  # จำนวน (ก้อน/กล่อง)
    return_item: bool = False  # เป็นสินค้าที่ขนกลับมาลานหรือไม่
    time_window_start: Optional[int] = None  # เวลาเริ่มต้นที่รับได้ (นาทีจากเที่ยงคืน, เช่น 480 = 08:00)
    time_window_end: Optional[int] = None  # เวลาสิ้นสุดที่รับได้ (นาทีจากเที่ยงคืน, เช่น 1020 = 17:00)
    service_time: Optional[int] = None  # เวลาที่ใช้ในการส่งสินค้า (นาที, default 30)

class PlanIn(BaseModel):
    name: str
    date: str
    origin_lat: float
    origin_lng: float
    lines: List[PlanLineIn]
    plan_type: str = "daily"  # daily, weekly, monthly, yearly
    mode: Optional[str] = "auto"  # auto, greedy, heuristic, ortools
    max_vehicles: Optional[int] = None  # 0 or null = auto
    consider_traffic: Optional[bool] = True
    consider_highway: Optional[bool] = True
    consider_flood: Optional[bool] = True
    consider_breakdown: Optional[bool] = True
    consider_hills: Optional[bool] = True
    return_items: Optional[List[PlanLineIn]] = None  # สินค้าที่ขนกลับมาลาน (Double Handling)

class RouteStop(BaseModel):
    code: str
    name: str
    lat: float
    lng: float
    w: float
    v: float
    mat: Optional[str] = None
    time_window_start: Optional[int] = None  # เวลาเริ่มต้นที่รับได้ (นาทีจากเที่ยงคืน)
    time_window_end: Optional[int] = None  # เวลาสิ้นสุดที่รับได้ (นาทีจากเที่ยงคืน)
    service_time: Optional[int] = None  # เวลาที่ใช้ในการส่งสินค้า (นาที)

class RouteResult(BaseModel):
    vehicle: VehicleIn
    distanceKm: float
    cost: float
    orders: List[RouteStop]

class PlanResult(BaseModel):
    name: str
    date: str
    origin_lat: float
    origin_lng: float
    totalKm: float
    totalCost: float
    totalW: float
    totalV: float
    routes: List[RouteResult]
    recommended_vehicles: Optional[int] = None
    actual_vehicles: Optional[int] = None

class IsochroneRequest(BaseModel):
    lat: float
    lng: float
    time_minutes: Optional[int] = 30
    distance_km: Optional[float] = None

class IsochroneResult(BaseModel):
    coordinates: List[List[float]]
    time_minutes: int
    distance_km: Optional[float] = None

class RouteFactorIn(BaseModel):
    name: str
    factor_type: str
    lat: float
    lng: float
    radius_km: float = 5.0
    severity: float = 1.0
    active: bool = True
    start_date: Optional[str] = None
    end_date: Optional[str] = None

class RouteFactorOut(RouteFactorIn):
    id: int

class LayoutOptimizationRequest(BaseModel):
    vehicle_plate: str
    products: List[dict]  # [{type, length, width, height, weight, stackable}]

class LayoutOptimizationResult(BaseModel):
    vehicle_plate: str
    total_volume_used: float
    total_weight_used: float
    utilization_percent: float
    layout: List[dict]  # 3D positions
    warnings: List[str] = []

class TSPRequest(BaseModel):
    """TSP (Travelling Salesman Problem) Request"""
    lon: List[float]  # Longitude list
    lat: List[float]  # Latitude list
    cost: bool = False  # Include time_step and distance_step details
    otsp: bool = True  # Open Loop TSP (return to start)
    mode: str = "t"  # RouteMode: t=fastest+traffic, c=fastest static, d=shortest static, e=shortest+traffic

class TSPResult(BaseModel):
    """TSP Response"""
    status: str
    message: str
    sequence: Optional[List[int]] = None  # Ordered list of indices
    locations: Optional[List[dict]] = None  # Array of {lat, lon}
    total_distance: Optional[int] = None  # Total distance in meters
    total_time: Optional[int] = None  # Total time in seconds
    time_step: Optional[List[dict]] = None  # Time details for each segment
    distance_step: Optional[List[dict]] = None  # Distance details for each segment

class RouteRequest(BaseModel):
    """Route Request for Longdo RouteServiceTruck"""
    waypoints: List[dict]  # List of {lat, lng} or {lon, lat}
    use_truck: bool = True  # Use Truck Routing API
    mode: str = "t"  # t=fastest+traffic, c=fastest static, d=shortest static, e=shortest+traffic

class TruckRouteResult(BaseModel):
    """Truck Route API Response (ไม่ใช่ RouteResult ที่ใช้ใน VRP)"""
    distance_km: float
    duration_seconds: int
    geometry: List[dict] = []  # Route geometry
    success: bool = True
    error: Optional[str] = None

class ProductIn(BaseModel):
    code: str
    name: str
    category: str  # ขวดเก่า, PAPER, PET, UBC, HDPE
    unit: str = "ก้อน"
    width_cm: float
    length_cm: float
    height_cm: float
    weight_kg: float
    pieces_per_box: Optional[int] = None
    stackable: bool = True
    max_stack: Optional[int] = None
    note: Optional[str] = None

class ProductOut(ProductIn):
    id: int
