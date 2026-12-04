"""مولّد تلقائياً — مكتبة aiodocker لـ APL.

مكتبة aiodocker للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiodocker، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIODOCKER_FUNCS = {
    "يودوكير_أنواع_اسينك_كونتينير_فاكتوري": "aiodocker.types.AsyncContainerFactory",
    "يودوكير_أنواع_بورت_معلومات": "aiodocker.types.PortInfo",
    "يودوكير_أنواع_سوبورتس_اقرأ": "aiodocker.types.SupportsRead",
    "يودوكير_أنواع_سوبورتس_اقرأ_اقرأ": "aiodocker.types.SupportsRead.read",
    "يودوكير_أنواع_سينتينيل": "aiodocker.types.Sentinel",
    "يودوكير_تاسكس_دوكير_تاسكس": "aiodocker.tasks.DockerTasks",
    "يودوكير_تاسكس_دوكير_تاسكس_قائمة": "aiodocker.tasks.DockerTasks.list",
    "يودوكير_تاسكس_دوكير_تاسكس_ينسبيكت": "aiodocker.tasks.DockerTasks.inspect",
    "يودوكير_تدفق_تدفق": "aiodocker.stream.Stream",
    "يودوكير_تدفق_تدفق_أغلق": "aiodocker.stream.Stream.close",
    "يودوكير_تدفق_تدفق_اقرأ_اوت": "aiodocker.stream.Stream.read_out",
    "يودوكير_تدفق_تدفق_اكتب_ين": "aiodocker.stream.Stream.write_in",
    "يودوكير_تدفق_ميساج": "aiodocker.stream.Message",
    "يودوكير_تشانيل_تشانيل": "aiodocker.channel.Channel",
    "يودوكير_تشانيل_تشانيل_بوبليش": "aiodocker.channel.Channel.publish",
    "يودوكير_تشانيل_تشانيل_سوبسكريب": "aiodocker.channel.Channel.subscribe",
    "يودوكير_تشانيل_تشانيل_سوبسكريبير": "aiodocker.channel.ChannelSubscriber",
    "يودوكير_تشانيل_تشانيل_سوبسكريبير_جلب": "aiodocker.channel.ChannelSubscriber.get",
    "يودوكير_جسونستريم_جسون_تدفق_تدفق": "aiodocker.jsonstream.json_stream_stream",
    "يودوكير_جسونستريم_جسون_تدفق_قائمة": "aiodocker.jsonstream.json_stream_list",
    "يودوكير_دوكير_دوكير": "aiodocker.docker.Docker",
    "يودوكير_دوكير_دوكير_أغلق": "aiodocker.docker.Docker.close",
    "يودوكير_دوكير_دوكير_اوث": "aiodocker.docker.Docker.auth",
    "يودوكير_دوكير_دوكير_فيرسيون": "aiodocker.docker.Docker.version",
    "يودوكير_دوكير_دوكير_كونتيكست_يندبوينت": "aiodocker.docker.DockerContextEndpoint",
    "يودوكير_سش_SSH_كونيكتور": "aiodocker.ssh.SSHConnector",
    "يودوكير_سش_SSH_كونيكتور_أغلق": "aiodocker.ssh.SSHConnector.close",
    "يودوكير_سش_SSH_كونيكتور_كونيكت": "aiodocker.ssh.SSHConnector.connect",
    "يودوكير_سوارم_دوكير_سوارم": "aiodocker.swarm.DockerSwarm",
    "يودوكير_سوارم_دوكير_سوارم_اربط": "aiodocker.swarm.DockerSwarm.join",
    "يودوكير_سوارم_دوكير_سوارم_ليف": "aiodocker.swarm.DockerSwarm.leave",
    "يودوكير_سوارم_دوكير_سوارم_ينسبيكت": "aiodocker.swarm.DockerSwarm.inspect",
    "يودوكير_سوارم_دوكير_سوارم_ينيت": "aiodocker.swarm.DockerSwarm.init",
    "يودوكير_سيرفيسيس_دوكير_سيرفيسيس": "aiodocker.services.DockerServices",
    "يودوكير_سيرفيسيس_دوكير_سيرفيسيس_إنشاء": "aiodocker.services.DockerServices.create",
    "يودوكير_سيرفيسيس_دوكير_سيرفيسيس_احذف": "aiodocker.services.DockerServices.delete",
    "يودوكير_سيرفيسيس_دوكير_سيرفيسيس_حدّث": "aiodocker.services.DockerServices.update",
    "يودوكير_سيرفيسيس_دوكير_سيرفيسيس_قائمة": "aiodocker.services.DockerServices.list",
    "يودوكير_سيرفيسيس_دوكير_سيرفيسيس_لوجس": "aiodocker.services.DockerServices.logs",
    "يودوكير_سيرفيسيس_دوكير_سيرفيسيس_ينسبيكت": "aiodocker.services.DockerServices.inspect",
    "يودوكير_سيستيم_دوكير_سيستيم": "aiodocker.system.DockerSystem",
    "يودوكير_سيستيم_دوكير_سيستيم_معلومات": "aiodocker.system.DockerSystem.info",
    "يودوكير_سيكريتس_دوكير_سيكريتس": "aiodocker.secrets.DockerSecrets",
    "يودوكير_سيكريتس_دوكير_سيكريتس_إنشاء": "aiodocker.secrets.DockerSecrets.create",
    "يودوكير_سيكريتس_دوكير_سيكريتس_احذف": "aiodocker.secrets.DockerSecrets.delete",
    "يودوكير_سيكريتس_دوكير_سيكريتس_حدّث": "aiodocker.secrets.DockerSecrets.update",
    "يودوكير_سيكريتس_دوكير_سيكريتس_قائمة": "aiodocker.secrets.DockerSecrets.list",
    "يودوكير_سيكريتس_دوكير_سيكريتس_ينسبيكت": "aiodocker.secrets.DockerSecrets.inspect",
    "يودوكير_فولوميس_دوكير_فولوم": "aiodocker.volumes.DockerVolume",
    "يودوكير_فولوميس_دوكير_فولوم_احذف": "aiodocker.volumes.DockerVolume.delete",
    "يودوكير_فولوميس_دوكير_فولوم_شو": "aiodocker.volumes.DockerVolume.show",
    "يودوكير_فولوميس_دوكير_فولوميس": "aiodocker.volumes.DockerVolumes",
    "يودوكير_فولوميس_دوكير_فولوميس_إنشاء": "aiodocker.volumes.DockerVolumes.create",
    "يودوكير_فولوميس_دوكير_فولوميس_برون": "aiodocker.volumes.DockerVolumes.prune",
    "يودوكير_فولوميس_دوكير_فولوميس_جلب": "aiodocker.volumes.DockerVolumes.get",
    "يودوكير_فولوميس_دوكير_فولوميس_قائمة": "aiodocker.volumes.DockerVolumes.list",
    "يودوكير_كونتينيرس_دوكير_كونتينير": "aiodocker.containers.DockerContainer",
    "يودوكير_كونتينيرس_دوكير_كونتينير_إحصاءات": "aiodocker.containers.DockerContainer.stats",
    "يودوكير_كونتينيرس_دوكير_كونتينير_إيقاف": "aiodocker.containers.DockerContainer.stop",
    "يودوكير_كونتينيرس_دوكير_كونتينير_اتاتش": "aiodocker.containers.DockerContainer.attach",
    "يودوكير_كونتينيرس_دوكير_كونتينير_احذف": "aiodocker.containers.DockerContainer.delete",
    "يودوكير_كونتينيرس_دوكير_كونتينير_انتظار": "aiodocker.containers.DockerContainer.wait",
    "يودوكير_كونتينيرس_دوكير_كونتينير_باوس": "aiodocker.containers.DockerContainer.pause",
    "يودوكير_كونتينيرس_دوكير_كونتينير_بدء": "aiodocker.containers.DockerContainer.start",
    "يودوكير_كونتينيرس_دوكير_كونتينير_بوت_ارتشيف": "aiodocker.containers.DockerContainer.put_archive",
    "يودوكير_كونتينيرس_دوكير_كونتينير_بورت": "aiodocker.containers.DockerContainer.port",
    "يودوكير_كونتينيرس_دوكير_كونتينير_توب": "aiodocker.containers.DockerContainer.top",
    "يودوكير_كونتينيرس_دوكير_كونتينير_جلب_ارتشيف": "aiodocker.containers.DockerContainer.get_archive",
    "يودوكير_كونتينيرس_دوكير_كونتينير_ريستارت": "aiodocker.containers.DockerContainer.restart",
    "يودوكير_كونتينيرس_دوكير_كونتينير_ريسيز": "aiodocker.containers.DockerContainer.resize",
    "يودوكير_كونتينيرس_دوكير_كونتينير_رينام": "aiodocker.containers.DockerContainer.rename",
    "يودوكير_كونتينيرس_دوكير_كونتينير_سجل": "aiodocker.containers.DockerContainer.log",
    "يودوكير_كونتينيرس_دوكير_كونتينير_شو": "aiodocker.containers.DockerContainer.show",
    "يودوكير_كونتينيرس_دوكير_كونتينير_كوميت": "aiodocker.containers.DockerContainer.commit",
    "يودوكير_كونتينيرس_دوكير_كونتينير_كيل": "aiodocker.containers.DockerContainer.kill",
    "يودوكير_كونتينيرس_دوكير_كونتينير_ونباوس": "aiodocker.containers.DockerContainer.unpause",
    "يودوكير_كونتينيرس_دوكير_كونتينير_ويبسوكيت": "aiodocker.containers.DockerContainer.websocket",
    "يودوكير_كونتينيرس_دوكير_كونتينير_يكسيك": "aiodocker.containers.DockerContainer.exec",
    "يودوكير_كونتينيرس_دوكير_كونتينيرس": "aiodocker.containers.DockerContainers",
    "يودوكير_كونتينيرس_دوكير_كونتينيرس_إنشاء": "aiodocker.containers.DockerContainers.create",
    "يودوكير_كونتينيرس_دوكير_كونتينيرس_إنشاء_ور_ريبلاك": "aiodocker.containers.DockerContainers.create_or_replace",
    "يودوكير_كونتينيرس_دوكير_كونتينيرس_برون": "aiodocker.containers.DockerContainers.prune",
    "يودوكير_كونتينيرس_دوكير_كونتينيرس_جلب": "aiodocker.containers.DockerContainers.get",
    "يودوكير_كونتينيرس_دوكير_كونتينيرس_شغّل": "aiodocker.containers.DockerContainers.run",
    "يودوكير_كونتينيرس_دوكير_كونتينيرس_قائمة": "aiodocker.containers.DockerContainers.list",
    "يودوكير_كونتينيرس_دوكير_كونتينيرس_كونتينير": "aiodocker.containers.DockerContainers.container",
    "يودوكير_كونتينيرس_دوكير_كونتينيرس_يكسيك": "aiodocker.containers.DockerContainers.exec",
    "يودوكير_كونفيجس_دوكير_كونفيجس": "aiodocker.configs.DockerConfigs",
    "يودوكير_كونفيجس_دوكير_كونفيجس_إنشاء": "aiodocker.configs.DockerConfigs.create",
    "يودوكير_كونفيجس_دوكير_كونفيجس_احذف": "aiodocker.configs.DockerConfigs.delete",
    "يودوكير_كونفيجس_دوكير_كونفيجس_حدّث": "aiodocker.configs.DockerConfigs.update",
    "يودوكير_كونفيجس_دوكير_كونفيجس_قائمة": "aiodocker.configs.DockerConfigs.list",
    "يودوكير_كونفيجس_دوكير_كونفيجس_ينسبيكت": "aiodocker.configs.DockerConfigs.inspect",
    "يودوكير_لوجس_دوكير_سجل": "aiodocker.logs.DockerLog",
    "يودوكير_لوجس_دوكير_سجل_إيقاف": "aiodocker.logs.DockerLog.stop",
    "يودوكير_لوجس_دوكير_سجل_سوبسكريب": "aiodocker.logs.DockerLog.subscribe",
    "يودوكير_لوجس_دوكير_سجل_شغّل": "aiodocker.logs.DockerLog.run",
    "يودوكير_لوجس_دوكير_سجل_ليستين": "aiodocker.logs.DockerLog.listen",
    "يودوكير_مولتيبليكسيد_مولتيبليكسيد_نتيجة": "aiodocker.multiplexed.MultiplexedResult",
    "يودوكير_مولتيبليكسيد_مولتيبليكسيد_نتيجة_تدفق": "aiodocker.multiplexed.multiplexed_result_stream",
    "يودوكير_مولتيبليكسيد_مولتيبليكسيد_نتيجة_فيتش": "aiodocker.multiplexed.MultiplexedResult.fetch",
    "يودوكير_مولتيبليكسيد_مولتيبليكسيد_نتيجة_فيتش_راو": "aiodocker.multiplexed.MultiplexedResult.fetch_raw",
    "يودوكير_مولتيبليكسيد_مولتيبليكسيد_نتيجة_قائمة": "aiodocker.multiplexed.multiplexed_result_list",
    "يودوكير_نوديس_دوكير_سوارم_نوديس": "aiodocker.nodes.DockerSwarmNodes",
    "يودوكير_نوديس_دوكير_سوارم_نوديس_احذف": "aiodocker.nodes.DockerSwarmNodes.remove",
    "يودوكير_نوديس_دوكير_سوارم_نوديس_حدّث": "aiodocker.nodes.DockerSwarmNodes.update",
    "يودوكير_نوديس_دوكير_سوارم_نوديس_قائمة": "aiodocker.nodes.DockerSwarmNodes.list",
    "يودوكير_نوديس_دوكير_سوارم_نوديس_ينسبيكت": "aiodocker.nodes.DockerSwarmNodes.inspect",
    "يودوكير_نيتوركس_دوكير_نيتورك": "aiodocker.networks.DockerNetwork",
    "يودوكير_نيتوركس_دوكير_نيتورك_احذف": "aiodocker.networks.DockerNetwork.delete",
    "يودوكير_نيتوركس_دوكير_نيتورك_ديسكونيكت": "aiodocker.networks.DockerNetwork.disconnect",
    "يودوكير_نيتوركس_دوكير_نيتورك_شو": "aiodocker.networks.DockerNetwork.show",
    "يودوكير_نيتوركس_دوكير_نيتورك_كونيكت": "aiodocker.networks.DockerNetwork.connect",
    "يودوكير_نيتوركس_دوكير_نيتوركس": "aiodocker.networks.DockerNetworks",
    "يودوكير_نيتوركس_دوكير_نيتوركس_إنشاء": "aiodocker.networks.DockerNetworks.create",
    "يودوكير_نيتوركس_دوكير_نيتوركس_برون": "aiodocker.networks.DockerNetworks.prune",
    "يودوكير_نيتوركس_دوكير_نيتوركس_جلب": "aiodocker.networks.DockerNetworks.get",
    "يودوكير_نيتوركس_دوكير_نيتوركس_قائمة": "aiodocker.networks.DockerNetworks.list",
    "يودوكير_وتيلس_بارس_كونتينت_نوع": "aiodocker.utils.parse_content_type",
    "يودوكير_وتيلس_بارس_نتيجة": "aiodocker.utils.parse_result",
    "يودوكير_وتيلس_فورمات_ينف": "aiodocker.utils.format_env",
    "يودوكير_وتيلس_كلين_طبّق": "aiodocker.utils.clean_map",
    "يودوكير_وتيلس_كلين_فيلتيرس": "aiodocker.utils.clean_filters",
    "يودوكير_وتيلس_كلين_نيتوركس": "aiodocker.utils.clean_networks",
    "يودوكير_وتيلس_كومبوس_اوث_هيدير": "aiodocker.utils.compose_auth_header",
    "يودوكير_وتيلس_مكتار_فروم_دوكيرفيل": "aiodocker.utils.mktar_from_dockerfile",
    "يودوكير_وتيلس_هتبيز": "aiodocker.utils.httpize",
    "يودوكير_وتيلس_هومان_منطقي": "aiodocker.utils.human_bool",
    "يودوكير_وتيلس_يدينتيكال": "aiodocker.utils.identical",
    "يودوكير_يفينتس_دوكير_يفينتس": "aiodocker.events.DockerEvents",
    "يودوكير_يفينتس_دوكير_يفينتس_إيقاف": "aiodocker.events.DockerEvents.stop",
    "يودوكير_يفينتس_دوكير_يفينتس_سوبسكريب": "aiodocker.events.DockerEvents.subscribe",
    "يودوكير_يفينتس_دوكير_يفينتس_شغّل": "aiodocker.events.DockerEvents.run",
    "يودوكير_يفينتس_دوكير_يفينتس_ليستين": "aiodocker.events.DockerEvents.listen",
    "يودوكير_يكسيبتيونس_دوكير_تدفق_خطأ": "aiodocker.exceptions.DockerStreamError",
    "يودوكير_يكسيبتيونس_دوكير_خطأ": "aiodocker.exceptions.DockerError",
    "يودوكير_يكسيبتيونس_دوكير_كونتيكست_TLS_خطأ": "aiodocker.exceptions.DockerContextTLSError",
    "يودوكير_يكسيبتيونس_دوكير_كونتيكست_خطأ": "aiodocker.exceptions.DockerContextError",
    "يودوكير_يكسيبتيونس_دوكير_كونتيكست_ينفاليد_خطأ": "aiodocker.exceptions.DockerContextInvalidError",
    "يودوكير_يكسيبتيونس_دوكير_كونتينير_خطأ": "aiodocker.exceptions.DockerContainerError",
    "يودوكير_يكسيكس_يكسيك": "aiodocker.execs.Exec",
    "يودوكير_يكسيكس_يكسيك_بدء": "aiodocker.execs.Exec.start",
    "يودوكير_يكسيكس_يكسيك_ريسيز": "aiodocker.execs.Exec.resize",
    "يودوكير_يكسيكس_يكسيك_ينسبيكت": "aiodocker.execs.Exec.inspect",
    "يودوكير_يماجيس_دوكير_يماجيس": "aiodocker.images.DockerImages",
    "يودوكير_يماجيس_دوكير_يماجيس_احذف": "aiodocker.images.DockerImages.delete",
    "يودوكير_يماجيس_دوكير_يماجيس_برون": "aiodocker.images.DockerImages.prune",
    "يودوكير_يماجيس_دوكير_يماجيس_برون_بويلدس": "aiodocker.images.DockerImages.prune_builds",
    "يودوكير_يماجيس_دوكير_يماجيس_بوش": "aiodocker.images.DockerImages.push",
    "يودوكير_يماجيس_دوكير_يماجيس_بول": "aiodocker.images.DockerImages.pull",
    "يودوكير_يماجيس_دوكير_يماجيس_بويلد": "aiodocker.images.DockerImages.build",
    "يودوكير_يماجيس_دوكير_يماجيس_تاج": "aiodocker.images.DockerImages.tag",
    "يودوكير_يماجيس_دوكير_يماجيس_جلب": "aiodocker.images.DockerImages.get",
    "يودوكير_يماجيس_دوكير_يماجيس_قائمة": "aiodocker.images.DockerImages.list",
    "يودوكير_يماجيس_دوكير_يماجيس_هيستوري": "aiodocker.images.DockerImages.history",
    "يودوكير_يماجيس_دوكير_يماجيس_يكسبورت_يماج": "aiodocker.images.DockerImages.export_image",
    "يودوكير_يماجيس_دوكير_يماجيس_يمبورت_يماج": "aiodocker.images.DockerImages.import_image",
    "يودوكير_يماجيس_دوكير_يماجيس_ينسبيكت": "aiodocker.images.DockerImages.inspect",
}

AIODOCKER_CONSTS = {
    "يودوكير_أنواع_TYPE_تشيكينج": "aiodocker.types.TYPE_CHECKING",
    "يودوكير_تدفق_TYPE_تشيكينج": "aiodocker.stream.TYPE_CHECKING",
    "يودوكير_سش_افتراضي_SSH_PORT": "aiodocker.ssh.DEFAULT_SSH_PORT",
    "يودوكير_كونتينيرس_TYPE_تشيكينج": "aiodocker.containers.TYPE_CHECKING",
    "يودوكير_كونستانتس_تدفق_هيدير_SIZE_BYTES": "aiodocker.constants.STREAM_HEADER_SIZE_BYTES",
    "يودوكير_لوجس_TYPE_تشيكينج": "aiodocker.logs.TYPE_CHECKING",
    "يودوكير_يكسيكس_TYPE_تشيكينج": "aiodocker.execs.TYPE_CHECKING",
    "يودوكير_يماجيس_TYPE_تشيكينج": "aiodocker.images.TYPE_CHECKING",
}

IMPORT_MODULES = ['aiodocker', 'aiodocker.channel', 'aiodocker.configs', 'aiodocker.constants', 'aiodocker.containers', 'aiodocker.docker', 'aiodocker.events', 'aiodocker.exceptions', 'aiodocker.execs', 'aiodocker.images', 'aiodocker.jsonstream', 'aiodocker.logs', 'aiodocker.multiplexed', 'aiodocker.networks', 'aiodocker.nodes', 'aiodocker.secrets', 'aiodocker.services', 'aiodocker.ssh', 'aiodocker.stream', 'aiodocker.swarm', 'aiodocker.system', 'aiodocker.tasks', 'aiodocker.types', 'aiodocker.utils', 'aiodocker.volumes']
IMPORT_CHECK = r"(?<![\w.])(?:aiodocker)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIODOCKER_HELP = [
    "# aiodocker - مكتبة aiodocker للغة APL",
]

_AIODOCKER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiodocker_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIODOCKER_CONSTS:
        return AIODOCKER_CONSTS[word]
    if word in AIODOCKER_FUNCS:
        return AIODOCKER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIODOCKER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIODOCKER_TOKEN.sub(_aiodocker_replace, text)
