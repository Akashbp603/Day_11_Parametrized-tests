import logging
import uuid

from fastapi import Depends, FastAPI, HTTPException, Request
from sqlmodel import Field, Session, SQLModel, create_engine

logging.basicConfig(level=logging.DEBUG, format="%(asctime)s %(levelname)s %(name)s %(message)s")
log = logging.getLogger("orders")

engine = create_engine("sqlite:///orders.db", connect_args={"check_same_thread": False})


class OrderIn(SQLModel):
    item: str = Field(min_length=1, max_length=50)
    quantity: int = Field(ge=1, le=100)
    price: int = Field(ge=1, le=100000)
    email: str


class Order(OrderIn, table=True):
    id: int | None = Field(default=None, primary_key=True)
    total: int = 0


def get_session():
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session


def mask(email: str) -> str:
    return email[:1] + "***"


def calculate_total(quantity: int, price: int) -> int:
    return quantity * price  


app = FastAPI()


@app.middleware("http")
async def add_request_id(request: Request, call_next):
    request.state.rid = str(uuid.uuid4())[:8]
    log.info("rid=%s start %s %s", request.state.rid, request.method, request.url.path)
    response = await call_next(request)
    response.headers["X-Request-ID"] = request.state.rid
    log.info("rid=%s end status=%s", request.state.rid, response.status_code)
    return response


@app.post("/orders", status_code=201)
def create_order(data: OrderIn, request: Request, session: Session = Depends(get_session)):
    rid = request.state.rid
    log.debug("rid=%s api input qty=%s price=%s email=%s", rid, data.quantity, data.price, mask(data.email))
    total = calculate_total(data.quantity, data.price)
    log.debug("rid=%s logic total=%s", rid, total)
    order = Order(**data.model_dump(), total=total)
    session.add(order)
    session.commit()
    session.refresh(order)
    log.info("rid=%s db saved id=%s total=%s", rid, order.id, order.total)
    return order


@app.get("/orders/{order_id}")
def read_order(order_id: int, request: Request, session: Session = Depends(get_session)):
    order = session.get(Order, order_id)
    if order is None:
        log.warning("rid=%s order not found id=%s", request.state.rid, order_id)
        raise HTTPException(404, "Order not found")
    return order