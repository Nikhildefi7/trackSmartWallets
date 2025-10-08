import time
import requests
from datetime import datetime, timedelta
from telegram import Bot
from telegram.error import InvalidToken, TelegramError

# ----------------- CONFIG -----------------
BSCSCAN_KEY = "ZM8ACMJB67C2IXKKBF8URFUNSY"
BOT_TOKEN   = "7630959746:AAGJFzFnxpInytbP6dj_5XXwmQ0Hgy76P94"
CHAT_ID     = 6162752044

# Test wallets (small batch for testing)
WATCH_WALLETS = [
  "0xc49653177548cda2077c1fdb275499e0238dd086",
  "0x083b52e2a78ef8ca34d3387812c3ae29e0a3bde4",
  "0x16fe85a2346fdadd2b661f4199fdf7e73a3d3336",
  "0x108387cfd741b70ffb725f8366453838582b3b32",
  "0x4dbdfed0b71ab048408334774f3259ce729d030c",
  "0x569b4514d0dca0a903f720448235a286a31846c7",
  "0x7a96be9c4b280f964248e9cd485944a13c2691d2",
  "0xb9f990fc0093abf8639c2e01a8838103f628b71e",
  "0xa65c74d146746929d910e61f0804f1ebc3e3f8a5",
  "0xd29bc5ec31ec6cef8edd8109976f86de7ca7760b",
  "0xc569324772b899b6bb887e7ecf762bed47e52277",
  "0xbc2185b7ef2b59a43b9c44139e742761cd98f341",
  "0xfdc4021cc0d340f7e14b216867103bba5bbc7363",
  "0xd5fbf4abd813142e2f8f4419bb8fcbab6a9a8701",
  "0x50c944e1c83a13bbbcf9222917edb17ce32d0176",
  "0x653742d9b13943a774e3873fa3764b443ed7b892",
  "0x35fbf5a55de091fd89d02af7bbd34a8a20e290ab",
  "0x7dcb0349991404a1d9e57dd9a32bfad9e4a8472d",
  "0xfb5f82eab52e6787c1967b7f48ca21b3b92ee685",
  "0xe8272931e4853c2eb071d079b11243bd295c8537",
  "0xdc91af3b76adfb7fd956ec7a1206797c0d93c8ac",
  "0x5d084cda0fa2978e0bf14a223906339fabc58e58",
  "0x3646c39ca9a5bce58a161e0f1713169089325809",
  "0x3194c3b66c694e5683127d942b3a3f5d8583eaa0",
  "0x2e1fc65eedc35aa7b8a4ca9cdbc3f834ddbe7703",
  "0xa7c28b1b58bf8969716737c94656c555e85c6093",
  "0xecd1f3e99caa4cdbf174ad12ce79d89a8ba54fca",
  "0x2d29fe613ebc0ac036eec5235dc65fc815f692c6",
  "0x124541c0fe7257b286f6b4cdd848cd514e690df3",
  "0xc060aff695e2443079556adf16e4f41a1ef67eb2",
  "0xb49fc0bcc93137368c3ffb4f7f1f7447d9f4ba85",
  "0x7f519735f34321c02eb26c225fa701b81c69c3e5",
  "0x78b1094269465e61b08fe6040db5cb754e85a159",
  "0x9897b49174dc565730ef1d116d80081574ccb3ec",
  "0x0f84d2da979180394fbf9c4499febd0f602a6767",
  "0x928743e2b2edff9d87b570b2db0928074785ac38",
  "0xd8c84a07acaeaff84e1fe671398fc9df03a84657",
  "0x07963f5d1236bae5566c318397612e310f605148",
  "0x4ddc284681c4291b6db64a6fdb5b2d10d40d1bf4",
  "0x674495201f43139c559568910726121e572c81e4",
  "0x083a92018ce140878484b3b9c5c7e34591d5a18d",
  "0x54b4bb7e37f5b90446e921fbc5c199c39491e7c3",
  "0x869f8870e19f1eae4e07ed0c264801f95a90f3e4",
  "0x5b453c5a3860edb7a7e1410066f4f7a5f40df51a",
  "0xb1f93b7951d53d93bc84bf55cfd4f67a019c7cfa",
  "0x4e43f18c9e08992465b45fb5d837f3a07f66785b",
  "0x6dec133b1d80d7df1ab27601493090711ed3bcba",
  "0x8107550530da1e62b357a0323b54de55be7721d5",
  "0x0a6ae2a16564109cefc178f6df7d98dd60cb6d5c",
  "0x74906f8b59a76b28248a8bd193319c3259d97806",
  "0x072ce06a4769b68f00ff4e30624554c5ecb0fca8",
  "0x51668c7e1f09618d55b599b9a15325e15caf61f9",
  "0x5250dbcf6ac11c4c2cbd8dcaf5a6d019f3268ea8",
  "0x1bf9c2f92aef24fb1cd5e8f9f7edc0c92ef5204a",
  "0x066a7c389e89a2b0dc6226badc5fc44400d9a883",
  "0x378405a9cc2b23ebf1b2b257f8330530a1ed21d6",
  "0x530238e21d93b91cf4e144380d38cc63761d7456",
  "0x6240851ca5260897b89499b255981b9f49e88888",
  "0x9bcdd1047c2d9e73e4cdc50b38de2443fd35fa38",
  "0x93eb001cc5568850a369198de0f50c22283ac4d4",
  "0x7c45e6dd0fb47a82283663415ab6da05283b39f2",
  "0x711281c1b26aaed86e40e4caaf76c1962b45e161",
  "0x6813cec8ae3b7b0f09d2db373711b99a5e0a7349",
  "0xa759333921f36aa5256ed10f51370dd58457a4bb",
  "0xc26dec5cfed5b018dceb6a2ef7482f3bb1d68d19",
  "0x48eecd4f2eafd6a779d2dd027a702487005038a8",
  "0x57ced05949a88b5b1446ade39f9d27d0a8e03786",
  "0x31333c2ff868163ac54086f4cdca69a554f6f420",
  "0x29c9f78a243aebe015dd03f896809d65032159c4",
  "0x55fd69e30b08fed10b70dac85456ba773f05a147",
  "0xa7bff14a9357372a6e56c366c12120d14a611403",
  "0x9401c81ec0fa3dd2aa6c9bcfe1dce4329a0968da",
  "0xa2d5f28452929251325a85e72295da336434105d",
  "0xd31b66ef5e3b01e34f7ba4b01f81a1ba4421745a",
  "0xd29b226ffbd5afdb7bdd0d7b605cb2f807a51efa",
  "0xdee10ae78f033bb971ba87eb5c38c79364fd1be7",
  "0xaffe2cdcc51266ab8f56b55bbc43e2165911af41",
  "0x773ca63ee09cfa76fd5aae097f763101adc2beae",
  "0x758b6382ad9a5262f0f3357f0b0feb02ac08ec73",
  "0x6cc7fbe4f2f9c2ca073084260bde92447402dbbd",
  "0x9092233dd5c275326a37720c01de10b6acce32ea",
  "0x8164c6aa4554f7caa6dc8e311ef4aea6b9f21041",
  "0x511ec8582defcecd47b1be9cf7ee8272d5b34f3b",
  "0x8f17269fe5401cde6c8c83e37f94954206832024",
  "0xde1430d9116b17c09bc16281140eb60995858f6b",
  "0x44d1cf677ba8ce96bfa398e6cabce5aea891566f",
  "0x7e3c2768b52e765c1fb4365aa1cd099bf908a61a",
  "0x6dc9b9e87d50191ed8e17ada1459ae4935490172",
  "0x1242c06d71f9bf7d94a03757db3269159d5c9061",
  "0x8dd42409a8809e9199e146af481b613f52fa934e",
  "0x255ecf7f25b88785e8eccf974901f8d197d8afd1",
  "0x492cba689a5560e98008c4d032a139f5c0d1ff6e",
  "0xa3d3fed954a332992cfec8c606eeb2a25fbb3864",
  "0x1b0b102c5ee767fbc422a9c04c4764d5f2175ac0",
  "0x036dae2378752c76f4e7fa7e2f5882877b86e4d2",
  "0xc76c568dd83c9c05d73ca4ffcf5fde89b56d87df",
  "0xf27af179f78bdb5f5377f709d5b2b438c2cb6694",
  "0x7b4dcc2aaf1bddf9e7ea743698ee4345d1e45538",
  "0x7551fd7a88afd941ddcc0a4f1cb62cf85afdae61",
  "0x609f2c912175f8cd4438c1882f291fa6a4b4c735",
  "0x32500f88e124c9364a159e4056dfa8284ffec06c",
  "0x2458888f69462e2ca1d02fdd46ac05557674be1e",
  "0xb70753e1182b80791b595329d51f54f676152e1c",
  "0xf642c2dab79c23cfb96c0434d30afd017a142421",
  "0x45d0d29c9987bfdc4a4a5974aa5bbaef950214a9",
  "0x18bc65e87280bc047c354e53e37c14fbd1ac594a",
  "0xaac08acd3c2a39cc652d23731d70f48f1d938b1e",
  "0x8d73a36d78e2ae4a437053c9ce3be70d483ab74d",
  "0xaf467808f1117c0c1189b91023b2265857b258ce",
  "0xeb89055e16ae1c1e42ad6770a7344ff5c7b4f31d",
  "0xf4e3bdaa19ca455b190977a623db05ee31316b06",
  "0xa1df5a39d5e779592bb76b9484745732e723f9ef",
  "0x0f3005eea4fd1c258fb41e99324aef7e09ddab88",
  "0x9a664e8ec2834e048b87ae03fc951f969a113d23",
  "0x0bc546926106e7c896cac36a81c924db13a214e3",
  "0x23029c520fefa3ee691696a32c41cc68b42c6cc5",
  "0xbfea879d8443de10b3f6fcf11b071a4a29c3a102",
  "0x207c3ea79169b45fd01155067c21e5866517ebe1",
  "0x1dfb986ac1a68e4fbcf4466e5a3cff538d51b9a8",
  "0xa3d297423b17a3894dddd582dc41ff20e237ab75",
  "0xfcfc3cd8cc507d73619221629131f209bff937b6",
  "0xa18309eaa80f271738ea2de6578006ddffaf9dab",
  "0x6bdf1feb467acce70af6195b88ccfac74d3a6e66",
  "0x2927d9a6786a236e37afcd9103daff3468308525",
  "0xfad38efecd37f9e6e9d3fcb1d2a0e1899339aaba",
  "0x4e250b99a507ef8ef00c070cfbc719cfb4387a74",
  "0x4907a035670293074dc8cec178aae9116fc043f8",
  "0xc14e2e7cbd0153cde91f14232f91faa5085254d0",
  "0x5e784c1a19cef648eda4178b5a74e4963b4dc428",
  "0x1d083aacd58d912a78b75d915fa088849cbe644c",
  "0x8670a54764108f7b215cc64eed143edccc8cdc90",
  "0x066f6ee5b0ac580d07cfffeebbf4f69a05032b0b",
  "0xfe708e18bae56be6e44dc73649d8b6d7c0085edd",
  "0x17412b2b513584c382e4e8dc34fc776a41395636",
  "0x62f002d44aa612162bcbde37acbb9006bf501822",
  "0xd63895d5c9c98d13e5533bc314081082beff0bfb",
  "0x9b232e401e715cd49bb97b6938a1db57d5a44d98",
  "0xa7d4ffc4eca3c71af150ce302560a9d04a1d2b9f",
  "0x345beee2ce2d8e3294ac7353cf19ece3ff61b507",
  "0xfdb729e994a7d411cc170b0fba5600f277b83e87",
  "0x863fba2e0ea0ea132980d0688263407645370c1f",
  "0x605effd2ca7abc9f030ce7a5981a038773a65386",
  "0x3c9362cbc18737492a5c9017b3048b1edb2570d0",
  "0x96c581309e58ff10e2b7aa74a661ec31c9ebd120",
  "0x70ea4b9c28fb445c0353c4849714a2176abcd9dc",
  "0x0d08decc133d1edeeec61d3949d2e69472c13431",
  "0x0d143756fc895e0b3b32fb124cdf5f643d6808ee",
  "0x8360abaef80c8587838e25752e672d0384cb9b15",
  "0x093520bc9b90eff54e276ab022c662659f43a37d",
  "0x2048924b957edb87084c57ec0d38437e3330521a",
  "0x28ddf82febffc3696dd66738af1ec162dc1189c8",
  "0x943e1566485ce6199af30ed4ab44aa73891157eb",
  "0x06fd478b5b82c30115f2c9d80a40944dff489b6a",
  "0xe42269f09aa23f73770cadb8ddbd0499c379ef34",
  "0x61888ae90e4e36fc4708021c21477873ea28185c",
  "0x7980549ee1ffee7d545ee990c3b6847e1d61c0ce",
  "0x8e6b3c9c72ca592bbab470f761fa869c174e9ea0",
  "0x2e9ea86ac75072b76812da721780023e5c783b13",
  "0xbf0d7c9c2dff40c265ee19ae096f51bac961da20",
  "0xcad125718b83c41a4b6adff9aba82cfb5de34d60",
  "0x5a80981164f238d1d59247906775856ceeefd226",
  "0xd31ce6605f986ea5c17fedd1bec1ee628b139116",
  "0xb6f9239e0683fde4bd89ca4dabf728602bd83456",
  "0x41ccc209d3ba4e81ef0c1fcb6d191127fb5b42f5",
  "0x23b9a9ae787cc4140fc14580cc6e75c0d2de660e",
  "0x0df831d3adb26dbb5c1094a1207cbf04556ed6db",
  "0xbe053615f67b836a4fded86076faf425b4c6a8f2",
  "0x4864c9771bab1c985ec52c11a904e499e1ebed38",
  "0x3e9b65638b45c3eb73099ae4aa1f5ccfb16a6519",
  "0x016eb02bbec0bbcb03e54f3c4e2f1914bc7db5bf",
  "0x1efdadfdb0b3a06fa5054974247fd4989d0b1af3",
  "0x34e3cb495e8ea7ae08e2490ed072e96184d12783",
  "0x4afe2d5d5fd04bcab9571c20bcbed681e45d460a",
  "0xfc70171ca5122d75d79bba78af9c47cb87550ced",
  "0x95faee9176d4ceda6b9d1cae3e3d3113143f8cd5",
  "0x548b038c5da1c5e5243b82e369ac218cac776317",
  "0x28816c4c4792467390c90e5b426f198570e29307",
  "0xb8293d274e4c45750f6f2da2514de33b5a728bfa",
  "0x0c33957f57a76fa22cd651e7a9d420337e755230",
  "0xd948f17d2c2b0a97f7b434ecfeff116095ee0b89",
  "0x4c5e0a2fc0d58b6c6727245132b24ce5d98ff8fc",
  "0x271fa1f118c5d99e70150ed0ba62143429d77789",
  "0x88096139c6ed4371d1b04b12014db12ac677ee4b",
  "0x3ba81130c30fe8a839bff958e8445281ddf72eb3",
  "0x2e8f89cf200cd622ce266722a89cb34cadd0301c",
  "0x9c50176f41bcfa88aed806a74f0c047e3b61e5a6",
  "0x3353c0b9a617e1bb7b0e94bbb06fde7f10104919",
  "0xca6fa8f1a6c757edcd060684885a2c44e95afefe",
  "0x3760cf4a4a844f9774469f48eab3280a4227049a",
  "0x2f84ebb2f7f8edcf8e83a75a12f32bd8d99de3e0",
  "0xce9955c7c5b9491d267d7f5f750b84b87ff14377",
  "0x51453cb5c7a855eb8ee8540c707d4ccb74228290",
  "0xd03353d8a531a7b05509f35fadef3e042188bdb5",
  "0x9eb8d8be20ce5fdf94176cb822010151f98f323f",
  "0x3391a39a1b508e54a361924a26056c01c1c2c07d",
  "0x0274bb62998152bc5386748a2f5e9b4a39cdfc8f",
  "0xc4505beecf86ff9f5dfed8f89266e7ef36130d0c",
  "0x62cc437177dd74534a8a7bc5a55ad53057030a3c",
  "0x156ece23606b61dbd1867a46ae997bc07937d30d",
  "0xc1a3f323b26aff63bb18db0f61b49324e2583d5c",
  "0xacd0cea3607626a6198bbb50718eb84ee7e5799d",
  "0x13eeded752c31b41bd6be9530c68ab6265500505",
  "0x103a1930acea13f97a25e398eb06f7d9b00daaa9",
  "0x843d1685bfa21764b4e92b79b2cf933ddab21005",
  "0xca434dfa3949a750dc15c15f44450c09a72621c4",
  "0xb3565965ad0306897c5c7eccbc217dcad808f5e5",
  "0xb999da0ab2cb8fbf493d0ca73672924ad1d111e5",
  "0xbf004bff64725914ee36d03b87d6965b0ced4903",
  "0x729b03f4592371a0eadd6e3800c9468b50c48b3f",
  "0x520049c62bb3d95a3081a3cd832f30e43bf39e59",
  "0x92c371744e71dbe58c603661ba8784fd76472e1b",
  "0x8c045dc1cb2ce74ab75d7ef7b939caf73031cbe1",
  "0x76f8a6939668d3d406e89d445a0aa705255b7bb3",
  "0xa0e7cb4627806302e4d2a63829568ba8e9663d12",
  "0x8d6e0d248acd9d85936bbddc156828a32e62a439",
  "0xfda04839bdba9d73354827433c5aa61d5d71d74c",
  "0x5b98be4437825faa0583e181f6426cabd1f323bd",
  "0x92be1f0f31be4d82435f9c6cd35095f9c4de1f75",
  "0x9b135f4937f84529bb8a77e7b47b4b89d438d70b",
  "0x4384b10fcdbc8996612f07ec5c219b72f924712f",
  "0x028f47adbf91e946ef127051370ddd12481dabfb",
  "0xe7b0b2631d3f646f98046e646781e47807d9be40",
  "0xe3728fd0ca12381787a05755889bf88950eba3cd",
  "0x0f1763bd82b21b71b417c2655ba54b09cd3c2539",
  "0xc727b771bf71045ca9b62806dde5b16c7fdf5982",
  "0x56d5f3491c100b00b9823fa427d8b92cd6a6fcae",
  "0xc91f066108410a1916e6473bdda6fd558f588cd9",
  "0x92a8cb204b979d76410fcc40e4f3d4b3680e8263",
  "0x1664b9b78ab487dd2a44391d95a264d083d73f12",
  "0x2adf961b40951736bcff3b36b7fb1cd5775475ba",
  "0xafaab57abb552c3d189e9efa3774df0ddaa02680",
  "0xe1ba341e8bae6c3f64846ffb391208bfa84b395d",
  "0xe1fa67018f9ca1f1c7de36c57c0980497b44f8d6",
  "0x06d90948fde68893600ee352a4e8d440731c6547",
  "0x3bf6ff31479e8f38d23d4383c89994e7df31d374",
  "0xfb646679c86dbab4bee0816d6f0165b444d2f7bc",
  "0xde031ae3c208b2bb4f278ecb413d7ded44c5e600",
  "0xa83b73f5644cde337b61da79589f10ea15548811",
  "0x42fbff25c0237b15dd2966065f72908bd8059289",
  "0xe5acdb78bd7b3185439545195e641efe29cbdcd0",
  "0x1ecf2d420a1cac9676520043488b9952b10db58f",
  "0x5d85bd0fead68fb21a6eba50d0a450edfc5a801d",
  "0xa65560023f1d991cb494b83918bd4344c76c0511",
  "0xa47c7f4003ceb55dbc78229353ddf0bc8fb39dcc",
  "0x5efea13b03810a571b32494b726f084079e4b0e8",
  "0xdb1d8353f5092b40c92c64206d7272b788ab80fb",
  "0x00a5fa3008a180dc25f0399a5678d38642bcaeb6",
  "0x0a3b069570d43ca76243aca778614abe14bef71e",
  "0x75fdc3621884135e99ebe426fb016d3dd23ba931",
  "0x571b6770ed63863d7cc7d461b1c4ec5504f17faa",
  "0xb0006e5ab631818a2896f99fa62e2dc9a5280aae",
  "0x1277659c93f9b7cb5a4713550e83e9da59192a47",
  "0x1f33ed40d9146d729e2b1f2c5522003b8d7edf29",
  "0xb8a1e2d424c6d81fc091f540945f014a558c0475",
  "0x819ac645ff9bdda7fd6f1fdf8dabc584c88578a6",
  "0xd4b4cab5cf150f46448a8b312cf4d96521953c5f",
  "0x7a0b10039d924d31ffaf1c09636c61438bdd2e88",
  "0x0a0c80a6c8233655c432e9f7d6c1758fa863067e",
  "0x00567d0e8187ee3ae5ea55b531fd436266b15d9e",
  "0x4a30496554ef401e4b687189f7df6efe4b3e0249",
  "0x0a5a17946a18de6a8a4c14e45e6cfd67b2d9d66c",
  "0xcc5ecdfc4f4b81e3363e6417031a4e3e3186a2f5",
  "0x71220c57c63a5abd21b0fe808523fb15e16e8213",
  "0xbbabd2b1018c8c0cfaa4c48b6053326cc82bcf4b",
  "0xda8b9c9ce88443537936c75952936da966c96426",
  "0x72bb99200a89e608658a9032aad5aef6a41dd46f",
  "0x664d6645a04be9e27a8b33088f85025f29d45dc1",
  "0x0a2d17313fe29de30c8fb0f85fa42e5a4ed3acc2",
  "0x43e117d5e013d01f9744b35ff058097ee6533e38",
  "0xc325a84c48a849bcb6fbdf936b71a628ff1aa530",
  "0xc40644aa6e0dcb974109bacad3c6215a22ca9470",
  "0xb07ea41a44c96e973dcbf6d81c3bd69c31fa5c5a",
  "0x073cb4936fee0c8ec68293edf640b5e0653f2222",
  "0x3fa248168570d7d863c2bc43bf05a6cdc1cb8a61",
  "0xdc3f3ada325dbdb81781a20eda140ef21c904cbc",
  "0xe37e42467fa70cf73a822376ce09841bde26010e",
  "0xf165d95f8f5d1639994ab3c668ccb66cf65cda13",
  "0x4e0cdf71d301133a896f33fdb726ded87fbc68d3",
  "0x9f12f27e9d64ed061fec82d61b46702189f529d4",
  "0x2fca694090db60545c10a6e3607e268d88d77777",
  "0xa44811e6aa6f2d3cdba655aa977522a228692562",
  "0x0314e136b60931c443d352eb083af26c04db3f12",
  "0x9ae428484e2bca5c80d574d29ae38255398b8bea",
  "0x3475831749ea6c9992e638d01427453b9cc83a12",
  "0x5831852d1afc1b1a3d782b4e734bccbea41e1dc9",
  "0xaa55b91d1b447aaf01d6168e36f3d29b6bafc78d",
  "0xaced071dd65b46d5fe2b3bfdcf8a28db56a04c22",
  "0x4b10707123c79f6e99be486dcd95d60323988d76",
  "0xf54f69832ac99e66e29caf854aa972388b3c25bd",
  "0xeb1222a0c07d4e62b0235d8b4b3e7e617d259be2",
  "0xd712366ced09cd14cae6bae46ab42b24cf5b5f2b",
  "0x6f83e25c9f4348eefb0766319093d82ea9777300",
  "0x77a692e79fff538aa4c4101aefdbc8f724b4f54f",
  "0x19e4289e85b9717af871415e883944a597bd8e07",
  "0xcc768421671c77b2af2998a9bbd59374503938e5",
  "0xd595710aedaba1d2e18bfdbab46ab796664c6d89",
  "0xacf1e98524761c0fc9909cdf580f685e8ddc8a88",
  "0x8f612291ed62079ed75dbb32503f2adc6e57bb8f",
  "0xf78b066050e00fdb9b980e265aa9f317ef4b947c",
  "0x3d06315c94ac30b6061c91caf748fc2db04a89f4",
  "0x32149cf3920589e78fd4c74213237bfe1d56b2dd",
  "0x13c0e0590412fcf5b9adcde9178d5c0bdd19a550",
  "0x077b9981bc8a2ca417cea41861111da63266988b",
  "0xf03de1cdf13378159db7c11fd54fdfee5bbe534d",
  "0x3591ca71bf8e446b60a1eb032480acc065299899",
  "0xbc2255fb3746403cf1858a69cdabd2e9be77c538",
  "0x989f862d34feded961674dd148c87aebe59fc8b4",
  "0x7325f5ba83cf8942b3941d874bf1aac13f0d5108",
  "0x1252ca190d42bb25c44b8008b044c9618220be87",
  "0x6df7f71f8c9786dcbb127bb957e3ec9695d7a66e",
  "0xbac453b9b7f53b35ac906b641925b2f5f2567a89",
  "0xae9b2082c9ef1edc7dba94e7297a1ec00da6cbd1",
  "0x3a8e5ba5aa9c2464c75621c2bffb9cf912db995d",
  "0xe277c5d08c712708c28c3266b7278027acb6634c",
  "0x6c841c63832eacac682563385210af18e9d3c24c",
  "0xa4de109e414acedf0a40c6937515740ef7761919",
  "0x567469503dbe791e2676e838cd39c115feb34e60",
  "0xd41feaa24dede516a501862cf1f376defb811772",
  "0x7303adf95b4bb407c95a3ac5f5b939f3e4393c13",
  "0x7d9471511a6c027e978adaf02014c3d2f40a0571",
  "0x07fd424c9f49ff45d628093b40964e8109080bf4",
  "0xd96304e38e6c71b7fb82d1ce47f6e4a804149f6a",
  "0x07591d902e68503c113ac4beca8abb3e3f6b0ab3",
  "0x818df867fb1e8b303954c493b565fb91184efebe",
  "0xa412183350a190a370c3104366140d6c4adfefee",
  "0xea11c3165335d4a5a7b2dd710e6336c00997703d",
  "0xeff07c10eca0575ffa021601c138152efbe9657d",
  "0xcea395a36686b1e1135aa2b2abbdbe61e911a174",
  "0x7b9761145ef55f33dfcd514f1e20f5313da978af",
  "0x9d20ba9518f1e0f2b95f54b49dc1f629e927606a",
  "0x64b23c2987aca16b3d3c55ad6f694058783c72ea",
  "0xd4229d8166dbaa45689589d59fa968abc840b20f",
  "0xf200ca045110621d3ea98394ae8b7c0467ef7110",
  "0x4705616d0a1511edcd4362eab030976cb0b24f9f",
  "0x07cdaf0140c60a0c34681065abf49bb8d85b8cbe",
  "0xba90b957bc7edf80f1d7eac43886905f29d6841e",
  "0x309b573046edd656e0b6d8e3e13d39499ed0f909",
  "0xe22b982d394ecc89febc8814ee1af9c3fc9f356c",
  "0xf89064cd4263680df2c36f16237f76eeb3b952bc",
  "0x87cf152640b9bfaf0fdf3011470165334f086fd2",
  "0xe16b706c138c0923970c73ba2ee385c4b1f0b202",
  "0x7065076b47c1a653749ceedeff7ffd1ac29c2035",
  "0x61d2799799afc6a29fd9e7139912e3582349e235",
  "0x4df495b783a9e849eebbe431d881d43a26f0f686",
  "0x15fc2ba42a358102044b2270e8207c296e8a3e3f",
  "0x9dbfded199ee3a6b291c223e65f97d387156aada",
  "0x8aab2decdccfa5f2bd4f5bf6545ded7ceab11c49",
  "0x558e254c1399766bddbabe6a5b3d44ccf627dbc4",
  "0x8f6448ea8a6a0d223acf4f2746dab5d032c65b72",
  "0x3f85a5d2e0c6a0585c31229a325247c0ef07bc18",
  "0x497520f2bf7ad2fa50cf9586ffc49e7cbd13816a",
  "0x07cca5374b11c668e0f424b7ed6d68c768721d3d",
  "0x3b95ce42128c6952cadda8107a8dcd31de0fe91f",
  "0x93c4b71be67252cda16a56921407dd4d1598dc41",
  "0x835d5fcb40fe561a71763c62afd898884a1c76bf",
  "0x7e8fb0392542812476d9f2d0d71c01d1fa0776c5"
]

POLL_INTERVAL_SECONDS = 15   # faster for testing
TIME_WINDOW_MINUTES   = 5
ALERT_THRESHOLD       = 2    # lower for testing
WALLET_BATCH_SIZE     = 2

# PancakeSwap Router
PANCAKE_ROUTER_ADDRESSES = {
    "0x10ed43c718714eb63d5aa57b78b54704e256024e".lower()
}

# ----------------- INIT TELEGRAM -----------------
try:
    bot = Bot(token=BOT_TOKEN)
    bot.send_message(chat_id=CHAT_ID, text="✅ Test bot started successfully!")
except InvalidToken:
    print("❌ Invalid Telegram Bot Token")
    exit()
except Exception as e:
    print(f"❌ Telegram error: {e}")
    exit()

# ----------------- STATE TRACKING -----------------
last_seen_tx = {}
recent_buys  = {}

# ----------------- HELPERS -----------------
def telegram_send(text):
    try:
        bot.send_message(chat_id=CHAT_ID, text=text, parse_mode="Markdown")
    except Exception as e:
        print("Telegram send failed:", e)

def fetch_token_txs(address, page=1, offset=10):
    url = (
        "https://api.bscscan.com/api"
        f"?module=account&action=tokentx&address={address}"
        f"&page={page}&offset={offset}&sort=desc&apikey={BSCSCAN_KEY}"
    )
    try:
        r = requests.get(url, timeout=10)
        if r.status_code != 200:
            return None, f"HTTP {r.status_code}"
        j = r.json()
        if j.get("status") != "1":
            return [], None
        return j.get("result", []), None
    except Exception as e:
        return None, str(e)

def is_probable_buy(tx):
    frm = tx.get("from","").lower()
    return frm in PANCAKE_ROUTER_ADDRESSES

def prune_old_buys():
    cutoff = datetime.utcnow() - timedelta(minutes=TIME_WINDOW_MINUTES)
    to_delete = []
    for contract, info in recent_buys.items():
        new_entries = [(w, dt) for (w, dt) in info["entries"] if dt >= cutoff]
        info["entries"] = new_entries
        info["wallets"] = set(w for w, _ in new_entries)
        if not info["entries"]:
            to_delete.append(contract)
    for c in to_delete:
        del recent_buys[c]

# ----------------- MAIN LOOP -----------------
print("🔍 Monitoring test wallets...")

i = 0
while True:
    batch = WATCH_WALLETS[i:i+WALLET_BATCH_SIZE]
    if not batch:
        i = 0
        time.sleep(POLL_INTERVAL_SECONDS)
        continue

    for w in batch:
        txs, err = fetch_token_txs(w)
        if err:
            print("Fetch error for", w, err)
            time.sleep(1)
            continue
        if not txs:
            continue

        latest_hash = txs[0]["hash"]
        if last_seen_tx.get(w) == latest_hash:
            continue

        for tx in txs:
            if tx["hash"] == last_seen_tx.get(w):
                break
            if tx.get("to","").lower() != w:
                continue
            if not is_probable_buy(tx):
                continue

            contract = tx.get("contractAddress")
            if not contract:
                continue

            now = datetime.utcnow()
            info = recent_buys.get(contract, {"wallets": set(), "entries": []})
            if w not in info["wallets"]:
                info["wallets"].add(w)
                info["entries"].append((w, now))
                recent_buys[contract] = info
                prune_old_buys()
                count = len(info["wallets"])
                print(f"[{now.isoformat()}] {w} bought {contract} -> count={count}") 
                if count >= ALERT_THRESHOLD:
                    text = f"🚨 *Hot Multi-Buy Alert*\n{count} wallets bought {contract}"
                    telegram_send(text)
                    info["alerted_at"] = now

        last_seen_tx[w] = latest_hash
        time.sleep(0.2)

    i += WALLET_BATCH_SIZE
    if i >= len(WATCH_WALLETS):
        i = 0
    time.sleep(POLL_INTERVAL_SECONDS)