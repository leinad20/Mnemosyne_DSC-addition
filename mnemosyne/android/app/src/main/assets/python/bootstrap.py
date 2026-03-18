#
# bootstrap.py
#

import json
import traceback

IMPORT_ERROR = None
try:
    from mnemosyne.android_python.mnemosyne_android import *
except Exception as e:
    IMPORT_ERROR = traceback.format_exc()
    print(IMPORT_ERROR)


def router(args):
    """Defines the router function that routes by function name.
    In and out args are in JSON format.

    """
    try:
        values = json.loads(args)
        print("router called with", values)
        if IMPORT_ERROR:
            raise RuntimeError(IMPORT_ERROR)
        function = routes[values.get('function')]
        res = function(values)
        status = "ok"
    except Exception as e:
        import io
        import traceback
        a = io.StringIO()
        traceback.print_exc(file=a)
        stack_trace = a.getvalue()
        print(stack_trace)
        res = stack_trace
        status = "fail"
    return json.dumps({
        'status': status,
        'result': res,
    })

ROUTE_NAMES = [
    "start_mnemosyne",
    "pause_mnemosyne",
    "stop_mnemosyne",
    "controller_heartbeat",
    "config_get",
    "config_set",
    "config_save",
    "review_controller_show_answer",
    "review_controller_grade_answer",
    "controller_show_sync_dialog_pre",
    "controller_sync",
    "controller_show_sync_dialog_post",
    "controller_star_current_card",
    "controller_add_tag_to_current_card",
    "controller_show_activate_cards_dialog_pre",
    "controller_show_activate_cards_dialog_post",
    "controller_set_study_mode_with_id",
    "controller_reset_study_mode",
    "controller_do_db_maintenance",
    "database_set_criterion_with_name",
    "database_release_connection",
]

routes = {}
for route_name in ROUTE_NAMES:
    route = globals().get(route_name)
    if route is not None:
        routes[route_name] = route
