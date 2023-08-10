import json
import logging

from django.conf import settings
from django.core.cache import cache

from config import default_configs
from config.models import Config


def log_debug(msg: str):
    logger = logging.getLogger('appointment')
    logger.debug(msg=msg, stacklevel=2)


def get_cache_key(namespace, key):
    return ':'.join(['config', namespace, key])


def set_config_to_cache(config):
    # cache example => {"config:namespace:key" : config}
    cache_key = get_cache_key(config.namespace, config.key)
    cache.set(cache_key, config)


def delete_config_from_cache(namespace, key):
    cache_key = get_cache_key(namespace, key)
    cache.delete(cache_key)


def get_config_from_cache(namespace, key):
    # cache example => {"config:namespace:key" : config}
    cache_key = get_cache_key(namespace, key)
    return cache.get(cache_key)


def get_config_from_db(namespace, key):
    try:
        config = Config.objects.get(namespace=namespace, key=key)
        set_config_to_cache(config)
        return config
    except Config.DoesNotExist:
        return None


#### public functions

def get_config(namespace, key):
    # =>read from cache
    config = get_config_from_cache(namespace, key)
    if not config:
        # =>read from db
        config = get_config_from_db(namespace, key)
    if not config:
        # => search on default configs
        for conf in default_configs.DEFAULT_CONFIGS:
            # =>check just local
            if 'just_local' in conf and settings.SERVER_MODE == 'cloud':
                continue
            # =>check match local conf
            if conf['namespace'] == namespace and conf['key'] == key:
                config = set_config(namespace, key, conf['value'], conf['data_type'], description=conf['description'],
                                    public=conf["public"])
                break
    return config


def set_config(namespace, key, value, data_type='string', description='', user=None, public: bool = False):
    try:
        # =>search on db
        config = Config.objects.get(namespace=namespace, key=key)
        config.value = json.dumps(
            value) if data_type == 'object' else str(value)
        if user:
            config.updated_by = user
        config.save()
    except Config.DoesNotExist:
        # =>create new config
        config = Config.objects.create(
            namespace=namespace,
            key=key,
            data_type=data_type,
            value=json.dumps(value) if data_type == 'object' else str(value),
            public=public,
            description=description
        )
        if user:
            config.created_by = user
            config.updated_by = user
            config.save()
    # =>update cache
    set_config_to_cache(config)
    return config


def get_configs_list(namespaces: list, parse_value=True):
    # =>get configs from db
    all_config = Config.objects.all()
    if 'all' not in namespaces:
        configs = all_config.filter(namespace__in=namespaces)
    else:
        configs = all_config
    # append default configs that not exist
    for conf in default_configs.DEFAULT_CONFIGS:
        # =>check just local
        if 'just_local' in conf and settings.SERVER_MODE == 'cloud':
            continue
        # =>check namespace is included
        if not conf['namespace'] in namespaces:
            if 'all' not in namespaces:
                continue
        exist = False
        # =>check if config is exists
        for elem in configs:
            if elem.namespace == conf['namespace'] and elem.key == conf['key']:
                exist = True
                break
        if exist:
            continue
        # =>add default config
        set_config(namespace=conf['namespace'], key=conf['key'], value=conf['value'], data_type=conf['data_type'],
                   description=conf['description'], public=conf["public"])
    # =>get configs from db (get new config)
    if 'all' not in namespaces:
        configs = all_config.filter(namespace__in=namespaces)
    return configs


def get_config_value(config: Config = None, namespace: str = None, key: str = None, default=None):
    if not config:
        config = get_config(namespace, key)
    if config is None:
        return default
    try:
        if config.data_type == 'object':
            return json.loads(config.value)
        if config.data_type == 'number':
            return int(config.value)
        if config.data_type == 'boolean':
            if config.value == 'True':
                return True
            else:
                return False
        return config.value
    except Exception as e:
        log_debug(msg=str(e))
        return config.value


def validate_value(value, data_type):
    # => check value type
    if data_type == 'number':
        if not value.isdigit():
            return None
    elif data_type == 'object':
        try:
            return json.dumps(json.loads(value))
        except ValueError as e:
            log_debug(msg=str(e))
            return None
    elif data_type == "boolean":
        if value in [True, 'true', 'True']:
            return str(True)
        elif value in [False, 'false', 'False']:
            return str(False)
        else:
            return None
    elif data_type == "string":
        pass
    else:
        return None
    return value


def search_config_value(search_param, namespaces: list):
    config_list = get_configs_list(namespaces)

    correct_list = []
    for co in config_list:
        if search_param in co.value:
            correct_list.append(co.key)
    return correct_list


def config_is_exist(namespace: str, key: str):
    if get_config(namespace=namespace, key=key):
        return True
    return False
