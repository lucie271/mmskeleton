import lazy_import

# pycocotools: correct module paths
pycocotools = lazy_import.lazy_module("pycocotools")
COCO = lazy_import.lazy_module("pycocotools.coco")         # use COCO.COCO
COCOeval = lazy_import.lazy_module("pycocotools.cocoeval") # use COCOeval.COCOeval

# IMPORTANT: do NOT define mmdet as a lazy module here.
# It breaks mmcv's registry introspection via inspect.getmodule(...).
mmdet = None

def get_mmdet():
    """Import mmdet only if/when you actually need it."""
    import importlib
    return importlib.import_module("mmdet")

def is_exist(module_name):
    try:
        __import__(module_name)
        return True
    except ImportError:
        return False