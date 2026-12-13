"""English translations keyed by source messages; never applied to user data."""

EN = {
    '有效期': 'Expiry',
    '域名范围：{0}\nDNS 服务商：{1}\n有效期：': 'Domains: {0}\nDNS provider: {1}\nExpiry: ',
    '仅剩{0}天': '{0} days left',
    '无证书': 'No certificate',
'个人网络 Caddy 配置与证书管理': 'Caddy configuration and certificate management for personal networks',
 '运行数据目录，默认 ~/.smooth-caddy/（数据库 smooth-caddy.db）': 'Data directory; default: ~/.smooth-caddy/ (database: '
                                                    'smooth-caddy.db)',
 '名称': 'Name',
 'root · 端口 22': 'root · Port 22',
 '已保存：': 'Saved: ',
 '证书名称：': 'Certificate name: ',
 '上游节点': 'Upstream node',
 '目标平台': 'Target platform',
 'CPU 架构': 'CPU architecture',
 '无': 'None',
 '已删除节点': 'Deleted node',
 'SSH 地址': 'SSH address',
 '未选择': 'Not selected',
 '上游中继区域': 'Upstream relay region',
 '公共证书来自 TLS证书页面。': 'Public certificates are managed on the TLS Certificates page.',
 '已删除区域': 'Deleted region',
 '服务方式': 'Service mode',
 '启用此区域': 'Enable this region',
 '监听 IP': 'Listen IP',
 'TLS 来源': 'TLS source',
 '（未启用）': ' (disabled)',
 'HTTP 端口仅用于 HTTPS 跳转。': 'The HTTP port is only used to redirect to HTTPS.',
 '覆盖 {0} 端口（默认 {1}）': 'Override {0} port (default: {1})',
 'Client 状态': 'Client status',
 '有效期至 2099-12-31。': 'Valid until 2099-12-31.',
 ' 端口': ' port',
 ' / 有效期': ' / Validity',
 '未配置 IP': 'IP not configured',
 '启用': 'Enable',
 '禁用': 'Disable',
 '域名已存在': 'Domain already exists',
 '端口': 'Port',
 '值': 'Value',
 '未填写': 'Not set',
 '服务域名': 'Domain',
 '请输入保存路径': 'Enter a save path',
 '保存路径不能是目录': 'The save path must be a file, not a directory',
 '设置': 'Settings',
 '载入': 'Load',
 '新增存档': 'New archive',
 '导入配置': 'Import configuration',
 '导出存档': 'Export archive',
 '将替换当前配置，不自动保存旧设置，也不创建新存档。': 'Replaces the current configuration without saving it or creating a new archive.',
 '确认后直接应用于当前配置，不创建新存档。': 'Applies directly to the current configuration after confirmation; no archive is created.',
 '源地址': 'Origin URL',
 '保存': 'Save',
 '取消': 'Cancel',
 '确认': 'Confirm',
 '确认危险操作': 'Confirm destructive action',
 'SSH 公钥与手动初始化': 'SSH public key and manual setup',
 '初始化': 'Initialize',
 '使用本软件前，必须设置一个口令。\n本程序将生成SSH密钥及根CA私钥，私钥均将受到以上口令保护。\n请妥善保管本程序的口令及数据目录。': 'Set an application password before '
                                                                         'using this software.\n'
                                                                         'The application will generate SSH '
                                                                         'and root CA private keys, '
                                                                         'protected by this password.\n'
                                                                         'Keep your application password and '
                                                                         'data directory safe.',
 '返回 · Esc': 'Back · Esc',
 '口令': 'Password',
 '口令不能为空': 'Password must not be empty',
 '两次口令不一致': 'Passwords do not match',
 '退出 · Esc': 'Exit · Esc',
 '保存 · ^s': 'Save · ^s',
 '验证危险操作': 'Verify destructive action',
 '保存路径': 'Save path',
 '确认口令': 'Confirm password',
 '初始化口令': 'Initial password',
 '初始化根CA名称': 'Initial root CA name',
 '确认 · ^y': 'Confirm · ^y',
 '验证': 'Verify',
 '公钥': 'Public key',
 '\nDebian / OpenSSH\n将公钥追加到 ~/.ssh/authorized_keys。\n\nOpenWrt / Dropbear\n将公钥追加到 /etc/dropbear/authorized_keys。\n\n确保授权登录的用户具备所需权限，并确保 SSHD 允许跳板转发。': '\n'
                                                                                                                                                        'Debian '
                                                                                                                                                        '/ '
                                                                                                                                                        'OpenSSH\n'
                                                                                                                                                        'Append '
                                                                                                                                                        'the '
                                                                                                                                                        'public '
                                                                                                                                                        'key '
                                                                                                                                                        'to '
                                                                                                                                                        '~/.ssh/authorized_keys.\n'
                                                                                                                                                        '\n'
                                                                                                                                                        'OpenWrt '
                                                                                                                                                        '/ '
                                                                                                                                                        'Dropbear\n'
                                                                                                                                                        'Append '
                                                                                                                                                        'the '
                                                                                                                                                        'public '
                                                                                                                                                        'key '
                                                                                                                                                        'to '
                                                                                                                                                        '/etc/dropbear/authorized_keys.\n'
                                                                                                                                                        '\n'
                                                                                                                                                        'Ensure '
                                                                                                                                                        'the '
                                                                                                                                                        'login '
                                                                                                                                                        'user '
                                                                                                                                                        'has '
                                                                                                                                                        'the '
                                                                                                                                                        'required '
                                                                                                                                                        'permissions '
                                                                                                                                                        'and '
                                                                                                                                                        'SSHD '
                                                                                                                                                        'allows '
                                                                                                                                                        'jump-host '
                                                                                                                                                        'forwarding.',
 '例如：Personal WEB': 'Example: Personal WEB',
 '确认 · ^s': 'Confirm · ^s',
 '停止申请？': 'Stop issuance?',
 '保留已完成结果，停止后续申请。': 'Keep completed results and stop further issuance.',
 '域名范围：{0}\nDNS 服务商：{1}\n状态：{2}\n有效期至：{3}': 'Domains: {0}\nDNS provider: {1}\nStatus: {2}\nValid until: {3}',
 '测试': 'Staging',
 '正式': 'Production',
 '凭据留空则保留原值；更换服务商需重新填写。': 'Leave credentials blank to keep existing values. Enter new credentials when '
                          'changing provider.',
 '通配证书同时包含根域名和一级通配域名。': 'Wildcard certificates cover the base domain and one level of subdomains.',
 '\n继续即同意 Let’s Encrypt 服务条款：\nhttps://letsencrypt.org/repository/': '\n'
                                                                     'Continuing accepts the Let’s Encrypt '
                                                                     'terms of service:\n'
                                                                     'https://letsencrypt.org/repository/',
 '编辑': 'Edit',
 '申请': 'Issue',
 '下载 / 更新': 'Download / Update',
 'lego 管理': 'lego Manager',
 '域名': 'Domain',
 '通配': 'Wildcard',
 '状态': 'Status',
 '有效期至': 'Valid until',
 '环境': 'Environment',
 '通配证书': 'Wildcard certificate',
 'DNS 服务商': 'DNS provider',
 '测试模式': 'Staging mode',
 '正式模式': 'Production mode',
 '证书：{0} 条\n继续即同意 Let’s Encrypt 服务条款：\nhttps://letsencrypt.org/repository/': 'Certificates: {0}\n'
                                                                             'Continuing accepts the Let’s '
                                                                             'Encrypt terms of service:\n'
                                                                             'https://letsencrypt.org/repository/',
 '\n\n最近申请失败：': '\n\nLast issuance error: ',
 '编辑 · ^o': 'Edit · ^o',
 '申请 · ^s': 'Issue · ^s',
 '读取本地版本': 'Reading local version',
 '检查更新': 'Check for updates',
 '下载 / 更新 · ^s': 'Download / Update · ^s',
 '本地版本：': 'Local version: ',
 '\n正在检查更新': '\nChecking for updates',
 '是': 'Yes',
 '否': 'No',
 '编辑公共 TLS': 'Edit public TLS',
 '新增公共 TLS': 'Add public TLS',
 '申请证书': 'Issue certificate',
 '强制申请？': 'Force issuance?',
 '申请证书？': 'Issue certificate?',
 '删除公共 TLS？': 'Delete public TLS?',
 '全部申请？': 'Issue all?',
 '公共 TLS 设置': 'Public TLS settings',
 '测试证书不受系统信任，不能用于正式服务。': 'Staging certificates are not trusted by the system and cannot be used in '
                         'production.',
 '强制申请': 'Force issuance',
 '申请完成': 'Issuance complete',
 '全部申请': 'Issue all',
 '\n删除本地配置与材料，不撤销已签发证书。': '\nDelete local configuration and material. Issued certificates are not revoked.',
 '联系邮箱': 'Contact email',
 '\n官方版本：': '\nOfficial version: ',
 '下载 / 更新 lego': 'Download / Update lego',
 '\n检查失败：': '\nUpdate check failed: ',
 'lego 已就绪': 'lego ready',
 '节点：{0}    站点：{1}    区域：{2}': 'Nodes: {0}    Sites: {1}    Regions: {2}',
 '节点': 'Nodes',
 '站点': 'Sites',
 '区域': 'Regions',
 '\n包含公共 CA 测试证书': '\nIncludes public CA staging certificates',
 '部署': 'Deployment',
 '导出': 'Export',
 '配置批次详情': 'Batch details',
 '新增配置批次': 'Create configuration batch',
 '返回': 'Back',
 '版本': 'Version',
 '来源': 'Source',
 '配置批次：': 'Configuration batch: ',
 '部署 · ^d': 'Deploy · ^d',
 '导出 package · ^e': 'Export package · ^e',
 'Caddy 版本：{0}\n节点（{1}）\n': 'Caddy version: {0}\nNodes ({1})\n',
 '配置批次已生成': 'Configuration batch created',
 '联网更新版本列表中': 'Refreshing version list online',
 '官方 / 本地': 'Official / Local',
 '导出 package': 'Export package',
 '部署包导出口令': 'Package export password',
 '新增配置批次\n': 'New configuration batch\n',
 '部署？': 'Deploy?',
 '新增并部署？': 'Create and deploy?',
 '官方': 'Official',
 '本地': 'Local',
 '更新超时，已保留版本列表。': 'Update timed out. Existing version list retained.',
 'package 已导出': 'Package exported',
 '部署配置批次': 'Deploy configuration batch',
 '新增并部署': 'Create and deploy',
 '已有': 'Cached',
 '需下载': 'Download required',
 '无法获取官方版本：': 'Cannot fetch official versions: ',
 '停止任务？': 'Stop task?',
 '停止后续工作，保留已完成操作和已校验缓存。': 'Stop further work. Keep completed operations and verified caches.',
 '停止部署？': 'Stop deployment?',
 '保留配置批次，停止后续工作。已提交的部署等待结果，不自动回滚。': 'Keep the configuration batch and stop further work. Submitted '
                                    'deployments wait for a result; no automatic rollback.',
 '已完成': 'Completed',
 '重试': 'Retry',
 '准备中': 'Preparing',
 '总体进度    {0} / {1}': 'Overall progress    {0} / {1}',
 '已跳过': 'Skipped',
 '失败': 'Failed',
 '已停止': 'Stopped',
 '进行中': 'Running',
 '等待中': 'Waiting',
 '{0} / {1}\n新指纹：{2}': '{0} / {1}\nNew fingerprint: {2}',
 '已用时 {0}:{1}': 'Elapsed {0}:{1}',
 '总大小未知': 'Total size unknown',
 '已停止后续工作，已完成操作保留。': 'Further work stopped. Completed operations retained.',
 '部署完成': 'Deployment complete',
 '跳过': 'Skip',
 '下载 ': 'Downloading ',
 '任务失败': 'Task failed',
 '未全部完成': 'Partially completed',
 '正在停止，等待当前操作安全结束': 'Stopping; waiting for the current operation to finish safely',
 '\n主机密钥已变化，请核实。': '\nHost key has changed. Verify it before continuing.',
 '任务暂停 / ': 'Task paused / ',
 '重新查询': 'Query again',
 '重试 · ^s': 'Retry · ^s',
 '停止': 'Stop',
 '\n原指纹：': '\nPrevious fingerprint: ',
 '信任 SSH 主机？': 'Trust SSH host?',
 'mTLS证书': 'mTLS Certificates',
 'TLS证书': 'TLS Certificates',
 'mTLS证书 / CA': 'mTLS Certificates / CA',
 '帮助': 'Help',
 '下一区域': 'Next region',
 '上一区域': 'Previous region',
 '启用 / 禁用': 'Enable / Disable',
 '新增': 'Add',
 '删除': 'Delete',
 '退出': 'Exit',
 '导航': 'Navigation',
 '名称不能为空': 'Name must not be empty',
 '名称已存在': 'Name already exists',
 '受影响上游引用：': 'Affected upstream references: ',
 '\n同时移除所有节点和站点的该区域设置。': "\nAlso remove this region's settings from all nodes and sites.",
 '\n这些节点的上游配置需要修正，否则无法生成配置批次。': '\n'
                                "Fix these nodes' upstream settings before generating configuration batches.",
 '证书名称': 'Certificate name',
 '重新初始化 CA': 'Reinitialize CA',
 '初始化 CA': 'Initialize CA',
 '使用说明': 'User guide',
 '未配置': 'Not configured',
 '关闭': 'Off',
 '站点 / 高级设置': 'Sites / Advanced settings',
 '已导出': 'Exported',
 '尚未初始化': 'Not initialized',
 '根 CA 是此网络的信任基础，请妥善保管口令及 数据目录。\n名称仅支持英文字母、数字、空格及 - _ .。': 'The root CA is the trust anchor for this '
                                                           'network. Keep the password and data directory '
                                                           'safe.\n'
                                                           'Names support only ASCII letters, digits, '
                                                           'spaces, and - _ .',
 '修改程序口令': 'Change application password',
 '重置 SSH 私钥？': 'Reset SSH private key?',
 '重新初始化 CA？': 'Reinitialize CA?',
 '无法新增配置批次': 'Cannot create configuration batch',
 '请初始化 CA、添加节点，并修正配置错误。': 'Initialize the CA, add nodes, and fix configuration errors.',
 '解锁程序': 'Unlock application',
 '配置批次': 'Configuration batch',
 '节点数': 'Nodes',
 '站点数': 'Sites',
 '区域数': 'Regions',
 '签发 Client': 'Issue Client certificate',
 '仅允许英文字母、数字、空格及 - _ .；有效期至 2099-12-31': 'ASCII letters, digits, spaces, and - _ . only; valid until '
                                         '2099-12-31',
 '删除配置批次？': 'Delete configuration batch?',
 '操作失败': 'Operation failed',
 '对所有站点统一生效。关闭后仍加密，但不验证源头证书的信任链和名称。\n不影响用户入口及节点间 TLS/mTLS。': 'Applies to all sites. Disabling keeps '
                                                             'encryption but skips origin certificate chain '
                                                             'and name verification.\n'
                                                             'User entry points and inter-node TLS/mTLS are '
                                                             'unaffected.',
 '覆盖现有文件？': 'Overwrite existing file?',
 '   └─ 暂无证书': '   └─ No certificates',
 '设置程序口令': 'Set application password',
 '创建 CA': 'Create CA',
 '修改全部私钥的保护口令，不改变证书或 SSH 身份。': 'Change the password protecting all private keys. Certificates and SSH '
                               'identity stay the same.',
 '全部节点共用此身份。重置后需手动更新节点信任公钥。\n已确认的节点主机指纹不清除。': 'All nodes share this identity. After resetting, manually '
                                              'update the trusted public key on each node.\n'
                                              'Previously confirmed host fingerprints are retained.',
 '清除所有 CA 及 Client 证书。\n区域、节点、站点、程序口令及 SSH 身份保留。': 'Delete all private CAs and Client certificates.\n'
                                                   'Keep regions, nodes, sites, application password, and '
                                                   'SSH identity.',
 '修改口令': 'Change password',
 '帮助 · F10': 'Help · F10',
 '退出 · ^q': 'Exit · ^q',
 '解锁': 'Unlock',
 '请输入程序口令。': 'Enter the application password.',
 '未填写 IP': 'IP not set',
 '已删除：': 'Deleted: ',
 '删除 ': 'Delete ',
 '校验 HTTPS 源证书': 'Verify HTTPS origin certificates',
 '导出 P12': 'Export P12',
 '导出信任 CA': 'Export trusted CA',
 '验证通过后将解锁，直至退出程序。': 'Verification unlocks the application until exit.',
 '统一保护 CA、Client 和 SSH 私钥；修改配置也需要解锁。': 'Protect CA, Client, and SSH private keys with one password. '
                                       'Configuration changes also require unlocking.',
 'CA 名称前缀': 'CA name prefix',
 '禁用 · ^t': 'Disable · ^t',
 '详情 · ^o': 'Details · ^o',
 '新增 · ^n': 'Add · ^n',
 '删除 · Del': 'Delete · Del',
 '导出 P12 · ^e': 'Export P12 · ^e',
 '返回证书 · Esc': 'Back to certificates · Esc',
 '导出信任 CA · ^e': 'Export trusted CA · ^e',
 '公共TLS设置': 'Public TLS settings',
 '高级设置': 'Advanced settings',
 'CA 管理': 'CA Manager',
 'SSH 公钥': 'SSH public key',
 '重置 SSH 私钥': 'Reset SSH private key',
 '\n删除此批次的配置、证书和记录，不影响已部署节点及已导出的 package。': '\n'
                                            "Delete this batch's configuration, certificates, and record. "
                                            'Deployed nodes and exported packages are unaffected.',
 '导出口令只保护此 P12 文件，与程序口令无关。': 'This export password protects only the P12 file and is separate from the '
                             'application password.',
 '根 CA 证书（DER / .cer），不含私钥。\nWindows：导入受信任的根证书颁发机构。\nAndroid：安装为 CA 证书，应用是否信任由应用决定。': 'Root CA certificate '
                                                                                      '(DER / .cer), without '
                                                                                      'private keys.\n'
                                                                                      'Windows: import into '
                                                                                      'Trusted Root '
                                                                                      'Certification '
                                                                                      'Authorities.\n'
                                                                                      'Android: install as a '
                                                                                      'CA certificate; '
                                                                                      'individual apps '
                                                                                      'decide whether to '
                                                                                      'trust it.',
 '平台': 'Platform',
 '中继上游IP': 'Upstream relay IP',
 '绑定地址({0})': 'Bind address ({0})',
 '例如：Personal-Phone': 'Example: Personal-Phone',
 ' 默认端口': ' default port',
 '展开': 'Expand',
 '上一项': 'Previous field',
 '下一项': 'Next field',
 '上一按钮': 'Previous button',
 '下一按钮': 'Next button',
 '选择': 'Select',
 'CA 名称过长，请缩短名称前缀': 'CA name is too long; shorten the prefix',
 '不支持的配置类型': 'Unsupported configuration type',
 '不支持删除此对象': 'Deletion is not supported for this object',
 '对象不存在': 'Object does not exist',
 '请先添加节点': 'Add nodes first',
 '请先初始化 CA': 'Initialize the CA first',
 '配置已变化，请重新生成': 'Configuration changed; generate again',
 '公共 TLS 环境已变化，请重新生成': 'Public TLS environment changed; generate again',
 '公共证书匹配已变化，请重新生成': 'Public certificate matching changed; generate again',
 '请选择 TLS 来源': 'Select a TLS source',
 '没有匹配的公共证书配置': 'No matching public certificate configuration',
 '公共证书校验失败：': 'Public certificate validation failed: ',
 '公共证书材料无效': 'Invalid public certificate material',
 'DNS 凭据缺失': 'DNS credentials missing',
 '待申请': 'Issuance pending',
 '待续签': 'Renewal pending',
 '仅允许英文字母、数字、空格及 - _ .': 'Only ASCII letters, digits, spaces, and - _ . are allowed',
 '名称不能超过 64 个字符': 'Name must not exceed 64 characters',
 '证书有效期已经结束': 'Certificate has already expired',
 '签发有效期超出 CA 有效期': "Certificate expiry exceeds the issuing CA's expiry",
 'CA 尚未初始化': 'CA is not initialized',
 'CA 已初始化；重新初始化需要明确确认': 'CA is already initialized; reinitialization requires explicit confirmation',
 'Client 名称已存在': 'Client name already exists',
 '启用状态必须为布尔值': 'Enabled state must be a boolean',
 '导出密码不能为空': 'Export password must not be empty',
 'Client 不存在': 'Client does not exist',
 '叶子用途无效': 'Invalid leaf certificate role',
 '证书用途不匹配': 'Certificate role does not match its usage',
 '未部署': 'Not deployed',
 '上传中': 'Uploading',
 '已上传': 'Uploaded',
 '部署中': 'Deploying',
 '确认部署结果': 'Checking deployment result',
 '部署成功': 'Deployment succeeded',
 '结果待确认': 'Result unconfirmed',
 '设置程序口令后生成 SSH 公钥': 'Set the application password to generate an SSH public key',
 '版本须为 vX.Y.Z': 'Version must use vX.Y.Z format',
 '配置批次没有节点': 'Configuration batch contains no nodes',
 '已停止后续工作': 'Further work stopped',
 '生成时配置发生变化，请选择已生成的配置批次重新部署': 'Configuration changed during generation; deploy the generated batch '
                              'separately',
 'SSH 未提供主机密钥': 'SSH did not provide a host key',
 '读取节点部署信息失败：': 'Cannot read node deployment information: ',
 '节点部署信息无效': 'Invalid node deployment information',
 '未确认主机身份': 'Host identity not confirmed',
 '查询 Caddy 版本失败：': 'Cannot query Caddy version: ',
 'Caddy 返回了无法识别的版本': 'Caddy returned an unrecognized version',
 '，需要二进制': '; binary required',
 '，仅更新配置': '; configuration update only',
 '已停止版本探测': 'Version probing stopped',
 '部署退出码：{0}': 'Deployment exit code: {0}',
 '：临时文件清理失败 ': ': temporary file cleanup failed ',
 '上传文件哈希不符': 'Uploaded file hash mismatch',
 '未收到安装退出码，部署结果待确认': 'No installation exit code received. Deployment status is unconfirmed.',
 '部署结果未确认。请在节点检查后选择跳过或停止；不会自动重复部署': 'Deployment result is unconfirmed. Check the node, then skip or stop; '
                                    'deployment will not be repeated automatically',
 '标准输出': 'stdout',
 '标准错误': 'stderr',
 '\n无法读取服务日志': '\nCannot read service logs',
 '\n服务日志：\n': '\nService logs:\n',
 '已停止下载': 'Download stopped',
 '下载文件超过大小限制': 'Download exceeds the size limit',
 '下载不完整，请重试': 'Download is incomplete; retry',
 '配置存在错误，不能生成': 'Cannot generate: configuration contains errors',
 '请先初始化 CA 并解锁程序': 'Initialize the CA and unlock the application first',
 '缺少公共证书：': 'Public certificate missing: ',
 '未安装': 'Not installed',
 'lego 不可用，需要兼容的 v5 版本': 'lego is unavailable; a compatible v5 version is required',
 '最新版本不属于兼容的 lego v5 系列': 'Latest release is not in the compatible lego v5 series',
 'lego 更新正在执行': 'lego update is already running',
 '下载 lego': 'Download lego',
 '校验文件': 'Verify files',
 '更新工具': 'Update tool',
 '已下载': 'Downloaded',
 '已通过': 'Verified',
 '请先在 lego 管理中下载工具': 'Download the tool in lego Manager first',
 '不支持的 lego 版本': 'Unsupported lego version',
 '当前平台不受支持': 'Current platform is not supported',
 '官方版本缺少当前平台文件或校验清单': 'Official release is missing the required binary or checksum list',
 'lego 文件校验失败': 'lego file verification failed',
 '非官方 lego 下载地址': 'Unofficial lego download URL',
 'lego 版本校验失败': 'lego version verification failed',
 '已停止更新': 'Update stopped',
 'lego 压缩包格式无效': 'Invalid lego archive',
 '中继 HTTPS': 'Relay HTTPS',
 '源头 HTTPS 校验设置必须为布尔值': 'HTTPS origin verification setting must be a boolean',
 '发布对应节点已删除': 'The node referenced by this release has been deleted',
 '配置格式不受支持': 'Unsupported configuration format',
 '节点配置标识不受支持': 'Unsupported node configuration identifier',
 '站点配置标识不受支持': 'Unsupported site configuration identifier',
 '请输入有效域名，不含协议、端口或路径': 'Enter a valid domain without a scheme, port, or path',
 '必须提供三个默认端口': 'Three default ports are required',
 '请选择目标平台': 'Select a target platform',
 '请选择 CPU 架构': 'Select a CPU architecture',
 '转发方式无效': 'Invalid forwarding mode',
 'SSH 路径存在循环': 'Cycle detected in SSH route',
 'SSH 上游未配置': 'SSH upstream is not configured',
 'SSH 上游已删除': 'SSH upstream has been deleted',
 '上游路径存在循环': 'Cycle detected in upstream route',
 '对象身份重复或为空': 'Duplicate or missing object identity',
 '域名已存在：': 'Domain already exists: ',
 '端口必须是 1–65535 的整数': 'Port must be an integer from 1 to 65535',
 '上游引用缺失，请重新选择': 'Upstream reference is missing; select it again',
 '区域引用不存在': 'Region reference does not exist',
 '端口配置数量无效': 'Invalid number of port settings',
 '监听冲突：{0}:{1}': 'Listen conflict: {0}:{1}',
 '源头须为 http/https 地址，可带端口，不带路径或凭据': 'Origin must be an http/https URL with an optional port, without a path '
                                    'or credentials',
 '区域服务原则无效': 'Invalid regional service mode',
 '名称已存在：': 'Name already exists: ',
 '上游区域未启用': 'Upstream region is disabled',
 '必须填写具体 IP，禁止通配地址': 'Enter a specific IP; wildcard addresses are not allowed',
 ' 的 SSH IP 无效': ' has an invalid SSH IP',
 ' 端口无效': ' port is invalid',
 '导出口令不能为空或包含换行及空字符': 'Export password must not be empty or contain newlines or null characters',
 '生成配置批次': 'Generate configuration batch',
 '部署到节点': 'Deploy to nodes',
 '申请公共TLS证书': 'Issue public TLS certificates',
 '任务身份重复': 'Duplicate task identity',
 '生成证书与配置': 'Generate certificates and configuration',
 '写入 metadata': 'Write metadata',
 '准备 Caddy 文件': 'Prepare Caddy files',
 '探测版本 / ': 'Probe version / ',
 '上传': 'Upload',
 '（通配）': ' (wildcard)',
 '保存配置 / ': 'Save configuration / ',
 '打包 / ': 'Package / ',
 '已保存': 'Saved',
 '无需申请': 'No issuance needed',
 '阿里云': 'Alibaba Cloud',
 '申请失败': 'Issuance failed',
 '未申请': 'Not issued',
 '准备签发工具': 'Prepare issuance tool',
 '准备账户': 'Prepare account',
 '检查证书': 'Check certificate',
 '保存证书': 'Save certificate',
 '联系邮箱格式无效': 'Invalid contact email',
 '证书记录不存在': 'Certificate record does not exist',
 '公共 TLS 数据格式不受支持，请先进行一次性转换': 'Unsupported public TLS data format; a one-time conversion is required',
 '证书材料不存在': 'Certificate material does not exist',
 '请输入域名，不含协议、路径或 *': 'Enter a domain without a scheme, path, or *',
 '请选择 DNS 服务商': 'Select a DNS provider',
 '有效': 'Valid',
 '已过期': 'Expired',
 '该证书正在申请': 'This certificate is already being issued',
 '已就绪': 'Ready',
 '没有可申请的证书': 'No certificates to issue',
 '证书环境已变化，请重新确认': 'Certificate environment changed; confirm again',
 '已停止申请': 'Issuance stopped',
 '证书内容无效': 'Invalid certificate contents',
 '证书与私钥不匹配': 'Certificate does not match the private key',
 '证书未覆盖申请域名': 'Certificate does not cover the requested domains',
 '证书不在有效期内': 'Certificate is outside its validity period',
 '域名格式无效': 'Invalid domain format',
 '请填写 DNS 凭据': 'Enter DNS credentials',
 '已有记录的域名范围不可修改，请新增记录': "Cannot change an existing record's domain coverage; create a new record",
 '验证中': 'Validating',
 '申请中': 'Issuing',
 '重新注册账户': 'Registering a new account',
 '证书链不完整或签名无效': 'Incomplete certificate chain or invalid signature',
 'ACME 状态路径无效': 'Invalid ACME state path',
 '[隐藏]': '[redacted]',
 '证书申请失败：\n': 'Certificate issuance failed:\n',
 '配置已修改，请重新申请': 'Configuration changed; issue again',
 '证书申请超时': 'Certificate issuance timed out',
 '获取校验清单 {0} / {1}': 'Fetching checksum list {0} / {1}',
 '连接下载服务器 {0} / {1}': 'Connecting to download server {0} / {1}',
 '校验并解压 {0} / {1}': 'Verifying and extracting {0} / {1}',
 '官方版本列表格式无效': 'Invalid official version list',
 '官方版本列表超过大小限制': 'Official version list exceeds the size limit',
 '版本或架构格式无效': 'Invalid version or architecture',
 '本地 Caddy 缓存校验失败': 'Local Caddy cache verification failed',
 '使用本地缓存 {0} / {1}': 'Using local cache {0} / {1}',
 '官方校验清单缺少所需架构': 'Official checksum list is missing the required architecture',
 '官方发行文件校验失败': 'Official release verification failed',
 '批次目录无效': 'Invalid batch directory',
 '批次目录超出数据目录': 'Batch directory is outside the data directory',
 '批次目录与标识不符': 'Batch directory does not match its identifier',
 '配置批次索引格式不受支持': 'Unsupported configuration batch index format',
 '配置批次 metadata 校验失败': 'Configuration batch metadata verification failed',
 '配置批次格式无效': 'Invalid configuration batch format',
 '请添加节点并修正配置错误': 'Add nodes and fix configuration errors',
 '输出类型无效': 'Invalid output type',
 '请输入部署包导出口令': 'Enter a package export password',
 '节点集合无效': 'Invalid node selection',
 '无需下载': 'No download needed',
 '只允许清理临时部署文件': 'Only temporary deployment files may be cleaned',
 'Caddy 发行包格式无效': 'Invalid Caddy release archive',
 '配置文件路径无效': 'Invalid configuration file path',
 '配置文件超出批次目录': 'Configuration file is outside the batch directory',
 '已停止生成配置批次': 'Configuration batch generation stopped',
 '已停止打包': 'Packaging stopped',
 '已打包': 'Packaged',
 '部署文件名无效': 'Invalid deployment filename',
 '配置批次不存在': 'Configuration batch does not exist',
 '配置文件缺失或损坏：': 'Configuration file missing or damaged: ',
 '部署文件损坏：': 'Deployment file damaged: ',
 '配置文件解密失败或已损坏：': 'Cannot decrypt configuration file, or file is damaged: ',
 '此 数据目录已有程序运行': 'Another application instance is using this data directory',
 '程序口令不能为空': 'Application password must not be empty',
 '请先解锁程序': 'Unlock the application first',
 '程序口令已被其他进程修改，请重新解锁': 'Application password changed in another process; unlock again',
 '缺少批次加密密钥': 'Batch encryption key missing',
 '请先设置程序口令': 'Set the application password first',
 '程序口令已设置': 'Application password is already set',
 '程序口令错误': 'Incorrect application password',
 '私钥数据损坏，无法解密': 'Private key data is damaged and cannot be decrypted',
 '此数据库不属于新实现；不会修改旧数据库': 'This database does not belong to this application; it will not be modified',
 '配置已被其他操作修改，请重新加载': 'Configuration changed elsewhere; reload before saving',
 '数据库版本较新，请升级程序；不会写入': 'Database was created by a newer version; upgrade the application. No data will be '
                       'written',
 '数据库版本不受支持；开发阶段需在程序外一次性转换': 'Unsupported database version; development data requires a one-time external '
                             'conversion',
 '任务计划执行期间不能改变': 'Task plan must not change during execution',
 '任务分组与子任务数量不符': 'Task groups and step counts do not match',
 '无效任务索引': 'Invalid task index',
 '未执行': 'Not run',
 '界面语言；覆盖全局配置，仅本次启动生效': 'UI language; overrides global settings for this launch only',
 '直连源头': 'Direct',
 '经上游转发': 'Via upstream',
 '私有 CA': 'Private CA',
 '公共 CA': 'Public CA',
 '不提供服务': 'Disabled',
 '旧配置格式或枚举值不受支持，未转换数据': 'Unsupported legacy configuration format or value; no data was converted',
 '旧数据库缺少配置记录': 'Legacy database has no configuration record',
 '旧数据库配置修订号不一致': 'Legacy database configuration revisions do not match',
 '迁移备份校验失败': 'Migration backup verification failed'}

EN.update({
    'SSH 路径': 'SSH path',
    'SSH 路径不能为空': 'SSH path is required',
    'SSH 每一跳必须恰好包含一个 IP': 'Each SSH hop must contain exactly one IP address',
    '第 {0} 行不是有效的 SSH IP 地址': 'Line {0} is not a valid SSH IP address',
    ' / SSH 第 {0} 跳': ' / SSH hop {0}',
    '每行一个 IP，按连接顺序填写，最后一行是目标节点。': 'One IP per line, in connection order. The last line is the target node.',
})

EN.update({
    '上游地址': 'Upstream address',
    '直达源头': 'Direct to origin',
    '留空直连源头；填写时必须指向已存在的中继服务地址和端口（HTTPS）。请避免转发环路。': 'Leave empty to connect directly to site origins. The HTTPS address and port must point to an existing relay service. Avoid forwarding loops.',
    '上游地址须为 HTTPS 地址，可带端口，不带路径、凭据或查询参数': 'Upstream address must be an HTTPS address with an optional port, without a path, credentials or query parameters',
    '同时移除所有节点和站点的该区域设置。': 'Also removes this region from every node and site.',
})

EN.update({
    '绑定地址': 'Bind addresses',
    '绑定地址必须为 IP 列表': 'Bind addresses must be a list of IPs',
    '第 {0} 行不是有效的绑定 IP 地址': 'Line {0} is not a valid bind IP address',
    '启用区域时至少填写一个绑定地址': 'An enabled region requires at least one bind address',
    '每行一个 IP，共用下面的一组端口。0.0.0.0 监听全部 IPv4，:: 监听全部 IPv6。': 'One IP per line, sharing the ports below. 0.0.0.0 binds all IPv4 addresses; :: binds all IPv6 addresses.',
    '{0} {1}（{2}）与{3} {4}（{5}）监听冲突，请修改绑定地址或端口': '{0} {1} ({2}) conflicts with {3} {4} ({5}); change the bind addresses or ports',
})

EN.update({
    'JSON 文件路径': 'JSON file path',
    '仅包含站点、节点、区域及顺序，不含 TLS / mTLS 配置与材料。': 'Sites, nodes, regions and ordering only; excludes TLS / mTLS configuration and materials.',
    '仅替换站点、节点、区域及站点全局选项；TLS / mTLS 保持不变。不自动保存旧设置。': 'Replace sites, nodes, regions and global site options only. TLS / mTLS remains unchanged. Previous settings are not automatically archived.',
    '保存存档': 'Save archive', '保存时间': 'Saved at',
    '停止后续工作并清理本机临时材料。已提交的部署等待结果，不自动回滚。': 'Stop remaining work and clean local temporary materials. Await submitted deployment results; no automatic rollback.',
    '准备运行材料': 'Prepare runtime materials', '删除存档': 'Delete archive', '删除存档？': 'Delete archive?',
    '存档': 'Archives', '存档不存在': 'Archive does not exist', '安装包已导出': 'Installer exported',
    '导入 JSON': 'Import JSON', '导出 .run': 'Export .run', '导出存档 JSON': 'Export archive JSON',
    '导出当前 JSON': 'Export current JSON', '就绪': 'Ready', '当前设置': 'Current settings',
    '当前设置：节点 {0} / 站点 {1} / 区域 {2} · {3}': 'Current settings: {0} nodes / {1} sites / {2} regions · {3}',
    '恢复': 'Restore', '无法准备运行材料': 'Cannot prepare runtime materials', '替换当前设置？': 'Replace current settings?',
    '设置已导出': 'Settings exported', '设置文件格式无效或版本不受支持': 'Invalid or unsupported settings file format',
    '设置文件超过 10 MiB': 'Settings file exceeds 10 MiB',
    '部署和导出仅支持当前设置': 'Deployment and export only support current settings',
    '部署当前设置': 'Deploy current settings', '配置存在错误': 'Configuration errors', '配置检查通过': 'Configuration checks passed',
    '选中存档': 'Selected archive',
})

EN.update({"请选择有效节点":"Select a valid node", "全部节点":"All nodes", "选中节点":"Selected node", "全部导出":"Export all", "全部部署":"Deploy all"})

EN.update({"节点 / SSH 目标":"Node / SSH target"})

EN.update({'HTTP 跳转端口与 HTTPS 或中继端口冲突':'HTTP redirect port conflicts with HTTPS or relay port',
'HTTP 跳转目标不唯一：':'Ambiguous HTTP redirect target: ', '启用服务':'Enable service', 'mTLS 验证':'mTLS verification',
'继承区域默认':'Inherit region default', '开启':'On', '继承':'Inherited', 'HTTP 跳转端口':'HTTP redirect port',
'节点统一的 HTTP 跳转入口，默认 80。':'Node-wide HTTP redirect listener; default port 80.',
'默认 TLS 来源':'Default TLS source', '默认 mTLS 验证':'Default mTLS verification'})

EN.update({"直连":"Direct", "HTTP 跳转端口为节点共用，修改后应用于所有区域。":"The HTTP redirect port is shared by this node; changes apply to all regions."})

EN.update({'HTTP 跳转端口无效':'Invalid HTTP redirect port'})

EN.update({'自定义配置':'Custom settings','私有CA':'Private CA','公共CA':'Public CA','关闭mTLS':'mTLS off','开启mTLS':'mTLS on'})

EN.update({'SSH 地址':'SSH address','上游':'Upstream','其它节点':'Other node','(经{0}个地址跳转)':'(via {0} jump addresses)'})

EN.update({'中继':'Relay','选择中继时，地址必须指向已存在的中继服务及其 HTTPS 端口。请避免转发环路。':'For relay mode, enter an existing relay service address and HTTPS port. Avoid forwarding loops.'})

EN.update({'未启用':'Not enabled'})

EN.update({
 '首页跳转路径': 'Homepage redirect path',
 '首页跳转可带查询参数，参数会显示在浏览器地址中。': 'Redirects may include query parameters, which will appear in the browser address.',
 '允许访问路径': 'Allowed paths',
 '路径配置格式无效': 'Invalid path configuration format',
 '首页跳转须为本站非根路径，可带查询参数，如 /ui/?host=10.10.10.1；不支持片段或占位符': 'Use a local non-root path with an optional query, e.g. /ui/?host=10.10.10.1; fragments and placeholders are not supported',
 '允许访问路径须为目录路径，每行一条，如 /s/，不支持通配符或查询参数': 'Enter one directory path per line, e.g. /s/, without wildcards or query strings',
 '首页跳转目标必须在允许访问路径内': 'The homepage redirect target must be within an allowed path',
 '首页跳转仅作用于 /；允许路径每行一条，留空不限制。不匹配返回 404。': 'Redirect applies only to /. Enter allowed paths one per line; leave blank for unrestricted access. Other paths return 404.',
})

EN.update({'启用中继服务':'Enable relay service','中继端口':'Relay port'})

EN.update({
    "语言": "Language",
    "界面语言": "Interface language",
    "自动（跟随系统）": "Auto (system)",
    "已保存，下次启动生效。": "Saved. Takes effect on next launch.",
    "语言设置下次启动生效；--language 可临时覆盖。": "Language changes take effect on next launch; --language overrides them temporarily.",
})

EN.update({'SSH（每行一个 IP，最后一行为目标）': 'SSH (one IP per line, target last)', '按连接顺序填写；用户 root，端口 22': 'In connection order; user root, port 22', '绑定地址（每行一个 IP，共用端口）': 'Bind addresses (one IP per line, shared ports)', '0.0.0.0：全部 IPv4；::：全部 IPv6': '0.0.0.0: all IPv4; ::: all IPv6', '覆盖 HTTP 端口（仅跳转至 HTTPS）': 'Override HTTP port (redirect to HTTPS only)', '覆盖 HTTPS 端口': 'Override HTTPS port', '首页跳转路径（仅作用于 /）': 'Homepage redirect (only /)', '可带查询参数，参数将显示在浏览器地址中': 'Query parameters are visible in the browser address', '允许访问路径（每行一条，留空不限制）': 'Allowed paths (one per line; blank for all)', '不匹配的路径返回 404': 'Unmatched paths return 404', 'TLS 来源（公共证书来自 TLS证书页面）': 'TLS source (public certificates from TLS page)', '中继 HTTPS 地址（指向现有服务，避免转发环路）': 'Relay HTTPS URL (existing service; avoid loops)', '通配证书（包含根域名和一级通配域名）': 'Wildcard certificate (root and first-level subdomains)', '留空保留原值；更换服务商需重新填写': 'Blank keeps existing value; re-enter if provider changes', '测试模式（证书不受信任，不能用于正式服务）': 'Test mode (untrusted; not for production)'})

EN.update({'界面语言（下次启动生效）': 'Interface language (effective on next launch)'})

EN.update({'校验源地址的 HTTPS 证书': 'Verify the source HTTPS certificate', '开启校验': 'Enable verification', 'mTLS 客户端证书验证': 'mTLS client certificate verification', '区域监听': 'Region listeners', '申请通配证书': 'Request a wildcard certificate', '开启测试模式': 'Enable test mode'})

EN.update({'导出部署包': 'Export deployment package'})

EN.update({'自动': 'Auto'})
