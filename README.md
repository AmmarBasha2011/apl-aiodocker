# مكتبة aiodocker للغة APL

مكتبة aiodocker للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aiodocker`.

## التثبيت

```
عمار مكتبة تحميل aiodocker
```

أو من داخل مشروعك:

```apl
استورد aiodocker
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aiodocker`، فلازم تكون متسطبة:

```
pip install aiodocker
```

## الكلمات اللي بتضيفها

**166 عنصراً عربياً** (الدوال: 158، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يودوكير_أنواع_اسينك_كونتينير_فاكتوري` | `aiodocker.types.AsyncContainerFactory` | دالة |
| `يودوكير_أنواع_بورت_معلومات` | `aiodocker.types.PortInfo` | دالة |
| `يودوكير_أنواع_سوبورتس_اقرأ` | `aiodocker.types.SupportsRead` | دالة |
| `يودوكير_أنواع_سوبورتس_اقرأ_اقرأ` | `aiodocker.types.SupportsRead.read` | دالة |
| `يودوكير_أنواع_سينتينيل` | `aiodocker.types.Sentinel` | دالة |
| `يودوكير_تاسكس_دوكير_تاسكس` | `aiodocker.tasks.DockerTasks` | دالة |
| `يودوكير_تاسكس_دوكير_تاسكس_قائمة` | `aiodocker.tasks.DockerTasks.list` | دالة |
| `يودوكير_تاسكس_دوكير_تاسكس_ينسبيكت` | `aiodocker.tasks.DockerTasks.inspect` | دالة |
| `يودوكير_تدفق_تدفق` | `aiodocker.stream.Stream` | دالة |
| `يودوكير_تدفق_تدفق_أغلق` | `aiodocker.stream.Stream.close` | دالة |
| `يودوكير_تدفق_تدفق_اقرأ_اوت` | `aiodocker.stream.Stream.read_out` | دالة |
| `يودوكير_تدفق_تدفق_اكتب_ين` | `aiodocker.stream.Stream.write_in` | دالة |
| `يودوكير_تدفق_ميساج` | `aiodocker.stream.Message` | دالة |
| `يودوكير_تشانيل_تشانيل` | `aiodocker.channel.Channel` | دالة |
| `يودوكير_تشانيل_تشانيل_بوبليش` | `aiodocker.channel.Channel.publish` | دالة |
| `يودوكير_تشانيل_تشانيل_سوبسكريب` | `aiodocker.channel.Channel.subscribe` | دالة |
| `يودوكير_تشانيل_تشانيل_سوبسكريبير` | `aiodocker.channel.ChannelSubscriber` | دالة |
| `يودوكير_تشانيل_تشانيل_سوبسكريبير_جلب` | `aiodocker.channel.ChannelSubscriber.get` | دالة |
| `يودوكير_جسونستريم_جسون_تدفق_تدفق` | `aiodocker.jsonstream.json_stream_stream` | دالة |
| `يودوكير_جسونستريم_جسون_تدفق_قائمة` | `aiodocker.jsonstream.json_stream_list` | دالة |
| `يودوكير_دوكير_دوكير` | `aiodocker.docker.Docker` | دالة |
| `يودوكير_دوكير_دوكير_أغلق` | `aiodocker.docker.Docker.close` | دالة |
| `يودوكير_دوكير_دوكير_اوث` | `aiodocker.docker.Docker.auth` | دالة |
| `يودوكير_دوكير_دوكير_فيرسيون` | `aiodocker.docker.Docker.version` | دالة |
| `يودوكير_دوكير_دوكير_كونتيكست_يندبوينت` | `aiodocker.docker.DockerContextEndpoint` | دالة |
| `يودوكير_سش_SSH_كونيكتور` | `aiodocker.ssh.SSHConnector` | دالة |
| `يودوكير_سش_SSH_كونيكتور_أغلق` | `aiodocker.ssh.SSHConnector.close` | دالة |
| `يودوكير_سش_SSH_كونيكتور_كونيكت` | `aiodocker.ssh.SSHConnector.connect` | دالة |
| `يودوكير_سوارم_دوكير_سوارم` | `aiodocker.swarm.DockerSwarm` | دالة |
| `يودوكير_سوارم_دوكير_سوارم_اربط` | `aiodocker.swarm.DockerSwarm.join` | دالة |
| `يودوكير_سوارم_دوكير_سوارم_ليف` | `aiodocker.swarm.DockerSwarm.leave` | دالة |
| `يودوكير_سوارم_دوكير_سوارم_ينسبيكت` | `aiodocker.swarm.DockerSwarm.inspect` | دالة |
| `يودوكير_سوارم_دوكير_سوارم_ينيت` | `aiodocker.swarm.DockerSwarm.init` | دالة |
| `يودوكير_سيرفيسيس_دوكير_سيرفيسيس` | `aiodocker.services.DockerServices` | دالة |
| `يودوكير_سيرفيسيس_دوكير_سيرفيسيس_إنشاء` | `aiodocker.services.DockerServices.create` | دالة |
| `يودوكير_سيرفيسيس_دوكير_سيرفيسيس_احذف` | `aiodocker.services.DockerServices.delete` | دالة |
| `يودوكير_سيرفيسيس_دوكير_سيرفيسيس_حدّث` | `aiodocker.services.DockerServices.update` | دالة |
| `يودوكير_سيرفيسيس_دوكير_سيرفيسيس_قائمة` | `aiodocker.services.DockerServices.list` | دالة |
| `يودوكير_سيرفيسيس_دوكير_سيرفيسيس_لوجس` | `aiodocker.services.DockerServices.logs` | دالة |
| `يودوكير_سيرفيسيس_دوكير_سيرفيسيس_ينسبيكت` | `aiodocker.services.DockerServices.inspect` | دالة |
| `يودوكير_سيستيم_دوكير_سيستيم` | `aiodocker.system.DockerSystem` | دالة |
| `يودوكير_سيستيم_دوكير_سيستيم_معلومات` | `aiodocker.system.DockerSystem.info` | دالة |
| `يودوكير_سيكريتس_دوكير_سيكريتس` | `aiodocker.secrets.DockerSecrets` | دالة |
| `يودوكير_سيكريتس_دوكير_سيكريتس_إنشاء` | `aiodocker.secrets.DockerSecrets.create` | دالة |
| `يودوكير_سيكريتس_دوكير_سيكريتس_احذف` | `aiodocker.secrets.DockerSecrets.delete` | دالة |
| `يودوكير_سيكريتس_دوكير_سيكريتس_حدّث` | `aiodocker.secrets.DockerSecrets.update` | دالة |
| `يودوكير_سيكريتس_دوكير_سيكريتس_قائمة` | `aiodocker.secrets.DockerSecrets.list` | دالة |
| `يودوكير_سيكريتس_دوكير_سيكريتس_ينسبيكت` | `aiodocker.secrets.DockerSecrets.inspect` | دالة |
| `يودوكير_فولوميس_دوكير_فولوم` | `aiodocker.volumes.DockerVolume` | دالة |
| `يودوكير_فولوميس_دوكير_فولوم_احذف` | `aiodocker.volumes.DockerVolume.delete` | دالة |
| `يودوكير_فولوميس_دوكير_فولوم_شو` | `aiodocker.volumes.DockerVolume.show` | دالة |
| `يودوكير_فولوميس_دوكير_فولوميس` | `aiodocker.volumes.DockerVolumes` | دالة |
| `يودوكير_فولوميس_دوكير_فولوميس_إنشاء` | `aiodocker.volumes.DockerVolumes.create` | دالة |
| `يودوكير_فولوميس_دوكير_فولوميس_برون` | `aiodocker.volumes.DockerVolumes.prune` | دالة |
| `يودوكير_فولوميس_دوكير_فولوميس_جلب` | `aiodocker.volumes.DockerVolumes.get` | دالة |
| `يودوكير_فولوميس_دوكير_فولوميس_قائمة` | `aiodocker.volumes.DockerVolumes.list` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينير` | `aiodocker.containers.DockerContainer` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينير_إحصاءات` | `aiodocker.containers.DockerContainer.stats` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينير_إيقاف` | `aiodocker.containers.DockerContainer.stop` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينير_اتاتش` | `aiodocker.containers.DockerContainer.attach` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينير_احذف` | `aiodocker.containers.DockerContainer.delete` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينير_انتظار` | `aiodocker.containers.DockerContainer.wait` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينير_باوس` | `aiodocker.containers.DockerContainer.pause` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينير_بدء` | `aiodocker.containers.DockerContainer.start` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينير_بوت_ارتشيف` | `aiodocker.containers.DockerContainer.put_archive` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينير_بورت` | `aiodocker.containers.DockerContainer.port` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينير_توب` | `aiodocker.containers.DockerContainer.top` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينير_جلب_ارتشيف` | `aiodocker.containers.DockerContainer.get_archive` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينير_ريستارت` | `aiodocker.containers.DockerContainer.restart` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينير_ريسيز` | `aiodocker.containers.DockerContainer.resize` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينير_رينام` | `aiodocker.containers.DockerContainer.rename` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينير_سجل` | `aiodocker.containers.DockerContainer.log` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينير_شو` | `aiodocker.containers.DockerContainer.show` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينير_كوميت` | `aiodocker.containers.DockerContainer.commit` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينير_كيل` | `aiodocker.containers.DockerContainer.kill` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينير_ونباوس` | `aiodocker.containers.DockerContainer.unpause` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينير_ويبسوكيت` | `aiodocker.containers.DockerContainer.websocket` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينير_يكسيك` | `aiodocker.containers.DockerContainer.exec` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينيرس` | `aiodocker.containers.DockerContainers` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينيرس_إنشاء` | `aiodocker.containers.DockerContainers.create` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينيرس_إنشاء_ور_ريبلاك` | `aiodocker.containers.DockerContainers.create_or_replace` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينيرس_برون` | `aiodocker.containers.DockerContainers.prune` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينيرس_جلب` | `aiodocker.containers.DockerContainers.get` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينيرس_شغّل` | `aiodocker.containers.DockerContainers.run` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينيرس_قائمة` | `aiodocker.containers.DockerContainers.list` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينيرس_كونتينير` | `aiodocker.containers.DockerContainers.container` | دالة |
| `يودوكير_كونتينيرس_دوكير_كونتينيرس_يكسيك` | `aiodocker.containers.DockerContainers.exec` | دالة |
| `يودوكير_كونفيجس_دوكير_كونفيجس` | `aiodocker.configs.DockerConfigs` | دالة |
| `يودوكير_كونفيجس_دوكير_كونفيجس_إنشاء` | `aiodocker.configs.DockerConfigs.create` | دالة |
| `يودوكير_كونفيجس_دوكير_كونفيجس_احذف` | `aiodocker.configs.DockerConfigs.delete` | دالة |
| `يودوكير_كونفيجس_دوكير_كونفيجس_حدّث` | `aiodocker.configs.DockerConfigs.update` | دالة |
| `يودوكير_كونفيجس_دوكير_كونفيجس_قائمة` | `aiodocker.configs.DockerConfigs.list` | دالة |
| `يودوكير_كونفيجس_دوكير_كونفيجس_ينسبيكت` | `aiodocker.configs.DockerConfigs.inspect` | دالة |
| `يودوكير_لوجس_دوكير_سجل` | `aiodocker.logs.DockerLog` | دالة |
| `يودوكير_لوجس_دوكير_سجل_إيقاف` | `aiodocker.logs.DockerLog.stop` | دالة |
| `يودوكير_لوجس_دوكير_سجل_سوبسكريب` | `aiodocker.logs.DockerLog.subscribe` | دالة |
| `يودوكير_لوجس_دوكير_سجل_شغّل` | `aiodocker.logs.DockerLog.run` | دالة |
| `يودوكير_لوجس_دوكير_سجل_ليستين` | `aiodocker.logs.DockerLog.listen` | دالة |
| `يودوكير_مولتيبليكسيد_مولتيبليكسيد_نتيجة` | `aiodocker.multiplexed.MultiplexedResult` | دالة |
| `يودوكير_مولتيبليكسيد_مولتيبليكسيد_نتيجة_تدفق` | `aiodocker.multiplexed.multiplexed_result_stream` | دالة |
| `يودوكير_مولتيبليكسيد_مولتيبليكسيد_نتيجة_فيتش` | `aiodocker.multiplexed.MultiplexedResult.fetch` | دالة |
| `يودوكير_مولتيبليكسيد_مولتيبليكسيد_نتيجة_فيتش_راو` | `aiodocker.multiplexed.MultiplexedResult.fetch_raw` | دالة |
| `يودوكير_مولتيبليكسيد_مولتيبليكسيد_نتيجة_قائمة` | `aiodocker.multiplexed.multiplexed_result_list` | دالة |
| `يودوكير_نوديس_دوكير_سوارم_نوديس` | `aiodocker.nodes.DockerSwarmNodes` | دالة |
| `يودوكير_نوديس_دوكير_سوارم_نوديس_احذف` | `aiodocker.nodes.DockerSwarmNodes.remove` | دالة |
| `يودوكير_نوديس_دوكير_سوارم_نوديس_حدّث` | `aiodocker.nodes.DockerSwarmNodes.update` | دالة |
| `يودوكير_نوديس_دوكير_سوارم_نوديس_قائمة` | `aiodocker.nodes.DockerSwarmNodes.list` | دالة |
| `يودوكير_نوديس_دوكير_سوارم_نوديس_ينسبيكت` | `aiodocker.nodes.DockerSwarmNodes.inspect` | دالة |
| `يودوكير_نيتوركس_دوكير_نيتورك` | `aiodocker.networks.DockerNetwork` | دالة |
| `يودوكير_نيتوركس_دوكير_نيتورك_احذف` | `aiodocker.networks.DockerNetwork.delete` | دالة |
| `يودوكير_نيتوركس_دوكير_نيتورك_ديسكونيكت` | `aiodocker.networks.DockerNetwork.disconnect` | دالة |
| `يودوكير_نيتوركس_دوكير_نيتورك_شو` | `aiodocker.networks.DockerNetwork.show` | دالة |
| `يودوكير_نيتوركس_دوكير_نيتورك_كونيكت` | `aiodocker.networks.DockerNetwork.connect` | دالة |
| `يودوكير_نيتوركس_دوكير_نيتوركس` | `aiodocker.networks.DockerNetworks` | دالة |
| `يودوكير_نيتوركس_دوكير_نيتوركس_إنشاء` | `aiodocker.networks.DockerNetworks.create` | دالة |
| `يودوكير_نيتوركس_دوكير_نيتوركس_برون` | `aiodocker.networks.DockerNetworks.prune` | دالة |
| `يودوكير_نيتوركس_دوكير_نيتوركس_جلب` | `aiodocker.networks.DockerNetworks.get` | دالة |
| `يودوكير_نيتوركس_دوكير_نيتوركس_قائمة` | `aiodocker.networks.DockerNetworks.list` | دالة |
| `يودوكير_وتيلس_بارس_كونتينت_نوع` | `aiodocker.utils.parse_content_type` | دالة |
| `يودوكير_وتيلس_بارس_نتيجة` | `aiodocker.utils.parse_result` | دالة |
| `يودوكير_وتيلس_فورمات_ينف` | `aiodocker.utils.format_env` | دالة |
| `يودوكير_وتيلس_كلين_طبّق` | `aiodocker.utils.clean_map` | دالة |
| `يودوكير_وتيلس_كلين_فيلتيرس` | `aiodocker.utils.clean_filters` | دالة |
| `يودوكير_وتيلس_كلين_نيتوركس` | `aiodocker.utils.clean_networks` | دالة |
| `يودوكير_وتيلس_كومبوس_اوث_هيدير` | `aiodocker.utils.compose_auth_header` | دالة |
| `يودوكير_وتيلس_مكتار_فروم_دوكيرفيل` | `aiodocker.utils.mktar_from_dockerfile` | دالة |
| `يودوكير_وتيلس_هتبيز` | `aiodocker.utils.httpize` | دالة |
| `يودوكير_وتيلس_هومان_منطقي` | `aiodocker.utils.human_bool` | دالة |
| `يودوكير_وتيلس_يدينتيكال` | `aiodocker.utils.identical` | دالة |
| `يودوكير_يفينتس_دوكير_يفينتس` | `aiodocker.events.DockerEvents` | دالة |
| `يودوكير_يفينتس_دوكير_يفينتس_إيقاف` | `aiodocker.events.DockerEvents.stop` | دالة |
| `يودوكير_يفينتس_دوكير_يفينتس_سوبسكريب` | `aiodocker.events.DockerEvents.subscribe` | دالة |
| `يودوكير_يفينتس_دوكير_يفينتس_شغّل` | `aiodocker.events.DockerEvents.run` | دالة |
| `يودوكير_يفينتس_دوكير_يفينتس_ليستين` | `aiodocker.events.DockerEvents.listen` | دالة |
| `يودوكير_يكسيبتيونس_دوكير_تدفق_خطأ` | `aiodocker.exceptions.DockerStreamError` | دالة |
| `يودوكير_يكسيبتيونس_دوكير_خطأ` | `aiodocker.exceptions.DockerError` | دالة |
| `يودوكير_يكسيبتيونس_دوكير_كونتيكست_TLS_خطأ` | `aiodocker.exceptions.DockerContextTLSError` | دالة |
| `يودوكير_يكسيبتيونس_دوكير_كونتيكست_خطأ` | `aiodocker.exceptions.DockerContextError` | دالة |
| `يودوكير_يكسيبتيونس_دوكير_كونتيكست_ينفاليد_خطأ` | `aiodocker.exceptions.DockerContextInvalidError` | دالة |
| `يودوكير_يكسيبتيونس_دوكير_كونتينير_خطأ` | `aiodocker.exceptions.DockerContainerError` | دالة |
| `يودوكير_يكسيكس_يكسيك` | `aiodocker.execs.Exec` | دالة |
| `يودوكير_يكسيكس_يكسيك_بدء` | `aiodocker.execs.Exec.start` | دالة |
| `يودوكير_يكسيكس_يكسيك_ريسيز` | `aiodocker.execs.Exec.resize` | دالة |
| `يودوكير_يكسيكس_يكسيك_ينسبيكت` | `aiodocker.execs.Exec.inspect` | دالة |
| `يودوكير_يماجيس_دوكير_يماجيس` | `aiodocker.images.DockerImages` | دالة |
| `يودوكير_يماجيس_دوكير_يماجيس_احذف` | `aiodocker.images.DockerImages.delete` | دالة |
| `يودوكير_يماجيس_دوكير_يماجيس_برون` | `aiodocker.images.DockerImages.prune` | دالة |
| `يودوكير_يماجيس_دوكير_يماجيس_برون_بويلدس` | `aiodocker.images.DockerImages.prune_builds` | دالة |
| `يودوكير_يماجيس_دوكير_يماجيس_بوش` | `aiodocker.images.DockerImages.push` | دالة |
| `يودوكير_يماجيس_دوكير_يماجيس_بول` | `aiodocker.images.DockerImages.pull` | دالة |
| `يودوكير_يماجيس_دوكير_يماجيس_بويلد` | `aiodocker.images.DockerImages.build` | دالة |
| `يودوكير_يماجيس_دوكير_يماجيس_تاج` | `aiodocker.images.DockerImages.tag` | دالة |
| `يودوكير_يماجيس_دوكير_يماجيس_جلب` | `aiodocker.images.DockerImages.get` | دالة |
| `يودوكير_يماجيس_دوكير_يماجيس_قائمة` | `aiodocker.images.DockerImages.list` | دالة |
| `يودوكير_يماجيس_دوكير_يماجيس_هيستوري` | `aiodocker.images.DockerImages.history` | دالة |
| `يودوكير_يماجيس_دوكير_يماجيس_يكسبورت_يماج` | `aiodocker.images.DockerImages.export_image` | دالة |
| `يودوكير_يماجيس_دوكير_يماجيس_يمبورت_يماج` | `aiodocker.images.DockerImages.import_image` | دالة |
| `يودوكير_يماجيس_دوكير_يماجيس_ينسبيكت` | `aiodocker.images.DockerImages.inspect` | دالة |
| `يودوكير_أنواع_TYPE_تشيكينج` | `aiodocker.types.TYPE_CHECKING` | ثابت |
| `يودوكير_تدفق_TYPE_تشيكينج` | `aiodocker.stream.TYPE_CHECKING` | ثابت |
| `يودوكير_سش_افتراضي_SSH_PORT` | `aiodocker.ssh.DEFAULT_SSH_PORT` | ثابت |
| `يودوكير_كونتينيرس_TYPE_تشيكينج` | `aiodocker.containers.TYPE_CHECKING` | ثابت |
| `يودوكير_كونستانتس_تدفق_هيدير_SIZE_BYTES` | `aiodocker.constants.STREAM_HEADER_SIZE_BYTES` | ثابت |
| `يودوكير_لوجس_TYPE_تشيكينج` | `aiodocker.logs.TYPE_CHECKING` | ثابت |
| `يودوكير_يكسيكس_TYPE_تشيكينج` | `aiodocker.execs.TYPE_CHECKING` | ثابت |
| `يودوكير_يماجيس_TYPE_تشيكينج` | `aiodocker.images.TYPE_CHECKING` | ثابت |
