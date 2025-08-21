from fluidkit import integrate
from tests.sample.app import app

import utils.transport
import utils.session
integrate(app, enable_fullstack=True)
