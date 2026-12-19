# AWS CLI 2.44.5 command catalog

463 top-level entries, including CLI utilities. Search by command or product name.
Run `python scripts/lookup.py GROUP` from the skill directory, then add an operation or
`--changes` or `--recent`. See [usage and limitations](lifecycle.md).
Counts include leaf commands such as waiters. Change counts measure lines of differences,
not launches. A new group gets one marker. A zero can still hide documentation or runtime changes.

## Added since 2.42.0 (November 20, 2026)

[`amplifygen3`](models/amplifygen3.json), [`amplifygen3-api`](models/amplifygen3-api.json), [`appconfigcloudextension`](models/appconfigcloudextension.json), [`appmonetization`](models/appmonetization.json), [`assurance`](models/assurance.json), [`backup-external`](models/backup-external.json), [`cloudextensions`](models/cloudextensions.json), [`coda`](models/coda.json), [`coda-access`](models/coda-access.json), [`context`](models/context.json), [`credentialbroker`](models/credentialbroker.json), [`credentialbroker-control`](models/credentialbroker-control.json), [`elb-proxy`](models/elb-proxy.json), [`partnercentral-analytics`](models/partnercentral-analytics.json), [`startups`](models/startups.json)

## Other additions since 2.32.34

[`abuse-signal`](models/abuse-signal.json), [`account-access`](models/account-access.json), [`account-access-runtime`](models/account-access-runtime.json), [`agent-discovery`](models/agent-discovery.json), [`agent-registry`](models/agent-registry.json), [`agent-registry-control`](models/agent-registry-control.json), [`agent-toolkit`](models/agent-toolkit.json), [`apiportal`](models/apiportal.json), [`cloudwatchomni`](models/cloudwatchomni.json), [`connecthealth`](models/connecthealth.json), [`connectscheduling`](models/connectscheduling.json), [`continuum`](models/continuum.json), [`devops-agent`](models/devops-agent.json), [`elementalinference`](models/elementalinference.json), [`endusermessaging`](models/endusermessaging.json), [`eventsv2`](models/eventsv2.json), [`iam-toolbox`](models/iam-toolbox.json), [`interconnect`](models/interconnect.json), [`lambda-core`](models/lambda-core.json), [`lambda-microvms`](models/lambda-microvms.json), [`lambda-web`](models/lambda-web.json), [`marketplace-discovery`](models/marketplace-discovery.json), [`network-security-manager`](models/network-security-manager.json), [`opensearchmemory`](models/opensearchmemory.json), [`partnercentral-marketing`](models/partnercentral-marketing.json), [`partnercentral-revenue-measurement`](models/partnercentral-revenue-measurement.json), [`payments`](models/payments.json), [`pricing-plan-manager`](models/pricing-plan-manager.json), [`resiliencehubv2`](models/resiliencehubv2.json), [`s3files`](models/s3files.json), [`sagemaker-gateway-runtime`](models/sagemaker-gateway-runtime.json), [`sagemaker-inference-router-runtime`](models/sagemaker-inference-router-runtime.json), [`sagemakerjobruntime`](models/sagemakerjobruntime.json), [`sagemakertrainingsessionruntime`](models/sagemakertrainingsessionruntime.json), [`securityagent`](models/securityagent.json), [`signer-data`](models/signer-data.json), [`signup`](models/signup.json), [`simpledbv2`](models/simpledbv2.json), [`supportauthz`](models/supportauthz.json), [`sustainability`](models/sustainability.json), [`update`](models/update.json), [`uxc`](models/uxc.json)

## No longer exposing commands from 2.32.34

evidently, finspace, iotanalytics, iotevents, iotevents-data, lex-models, lookoutequipment, panorama, simspaceweaver, tnb. Verify migration paths before using old guides.

## All groups

| Group | AWS model name | Commands | Since 2.32.34 | Since 2.42.0 |
|---|---|---:|---:|---:|
| [`abuse-signal`](models/abuse-signal.json) | AWS Abuse Signal API | 4 | 1 | 0 |
| [`accessanalyzer`](models/accessanalyzer.json) | Access Analyzer | 39 | 21 | 0 |
| [`account-access-runtime`](models/account-access-runtime.json) | Account Access Runtime | 2 | 1 | 0 |
| [`account-access`](models/account-access.json) | Account Access | 12 | 1 | 0 |
| [`account`](models/account.json) | AWS Account | 18 | 6 | 0 |
| [`acm-pca`](models/acm-pca.json) | AWS Certificate Manager Private Certificate Authority | 32 | 15 | 14 |
| [`acm`](models/acm.json) | AWS Certificate Manager | 60 | 51 | 16 |
| [`agent-discovery`](models/agent-discovery.json) | Agent Discovery | 1 | 1 | 0 |
| [`agent-registry-control`](models/agent-registry-control.json) | Agent Registry Control | 28 | 1 | 18 |
| [`agent-registry`](models/agent-registry.json) | Agent Registry | 7 | 1 | 0 |
| [`agent-toolkit`](models/agent-toolkit.json) | AgentToolkit | 9 | 1 | 0 |
| [`aiops`](models/aiops.json) | AWS AI Ops | 11 | 0 | 0 |
| [`amp`](models/amp.json) | Amazon Prometheus Service | 50 | 10 | 0 |
| [`amplify`](models/amplify.json) | AWS Amplify | 37 | 0 | 0 |
| [`amplifybackend`](models/amplifybackend.json) | AmplifyBackend | 31 | 0 | 0 |
| [`amplifygen3-api`](models/amplifygen3-api.json) | AWS Amplify Gen 3 | 83 | 1 | 1 |
| [`amplifygen3`](models/amplifygen3.json) | CLI utility | 134 | 1 | 1 |
| [`amplifyuibuilder`](models/amplifyuibuilder.json) | AWS Amplify UI Builder | 28 | 0 | 0 |
| [`apigateway`](models/apigateway.json) | Amazon API Gateway | 124 | 5 | 0 |
| [`apigatewaymanagementapi`](models/apigatewaymanagementapi.json) | AmazonApiGatewayManagementApi | 3 | 0 | 0 |
| [`apigatewayv2`](models/apigatewayv2.json) | AmazonApiGatewayV2 | 103 | 1 | 0 |
| [`apiportal`](models/apiportal.json) | APIPortal | 46 | 1 | 0 |
| [`appconfig`](models/appconfig.json) | Amazon AppConfig | 57 | 61 | 0 |
| [`appconfigcloudextension`](models/appconfigcloudextension.json) | AWS AppConfig Cloud Extension | 2 | 1 | 1 |
| [`appconfigdata`](models/appconfigdata.json) | AWS AppConfig Data | 2 | 0 | 0 |
| [`appfabric`](models/appfabric.json) | AppFabric | 26 | 0 | 0 |
| [`appflow`](models/appflow.json) | Amazon Appflow | 25 | 3 | 0 |
| [`appintegrations`](models/appintegrations.json) | Amazon AppIntegrations Service | 23 | 9 | 0 |
| [`application-autoscaling`](models/application-autoscaling.json) | Application Auto Scaling | 14 | 1 | 0 |
| [`application-insights`](models/application-insights.json) | Amazon CloudWatch Application Insights | 33 | 0 | 0 |
| [`application-signals`](models/application-signals.json) | Amazon CloudWatch Application Signals | 30 | 21 | 0 |
| [`applicationcostprofiler`](models/applicationcostprofiler.json) | AWS Application Cost Profiler | 6 | 0 | 0 |
| [`appmesh`](models/appmesh.json) | AWS App Mesh | 38 | 0 | 0 |
| [`appmonetization`](models/appmonetization.json) | AWS App Monetization | 48 | 1 | 1 |
| [`apprunner`](models/apprunner.json) | AWS App Runner | 37 | 0 | 0 |
| [`appstream`](models/appstream.json) | Amazon AppStream | 92 | 47 | 20 |
| [`appsync`](models/appsync.json) | AWS AppSync | 74 | 0 | 0 |
| [`arc-region-switch`](models/arc-region-switch.json) | ARC - Region switch | 24 | 18 | 0 |
| [`arc-zonal-shift`](models/arc-zonal-shift.json) | AWS ARC - Zonal Shift | 15 | 0 | 0 |
| [`artifact`](models/artifact.json) | AWS Artifact | 17 | 9 | 0 |
| [`assurance`](models/assurance.json) | AWS Assurance | 90 | 1 | 1 |
| [`athena`](models/athena.json) | Amazon Athena | 76 | 17 | 7 |
| [`auditmanager`](models/auditmanager.json) | AWS Audit Manager | 62 | 0 | 0 |
| [`autoscaling-plans`](models/autoscaling-plans.json) | AWS Auto Scaling Plans | 6 | 0 | 0 |
| [`autoscaling`](models/autoscaling.json) | Auto Scaling | 68 | 31 | 0 |
| [`b2bi`](models/b2bi.json) | AWS B2B Data Interchange | 31 | 0 | 0 |
| [`backup-external`](models/backup-external.json) | AWS Backup External | 31 | 1 | 1 |
| [`backup-gateway`](models/backup-gateway.json) | AWS Backup Gateway | 25 | 1 | 0 |
| [`backup`](models/backup.json) | AWS Backup | 116 | 27 | 12 |
| [`backupsearch`](models/backupsearch.json) | AWS Backup Search | 12 | 0 | 0 |
| [`batch`](models/batch.json) | AWS Batch | 48 | 45 | 0 |
| [`bcm-dashboards`](models/bcm-dashboards.json) | AWS Billing and Cost Management Dashboards | 15 | 15 | 0 |
| [`bcm-data-exports`](models/bcm-data-exports.json) | AWS Billing and Cost Management Data Exports | 12 | 4 | 0 |
| [`bcm-pricing-calculator`](models/bcm-pricing-calculator.json) | AWS Billing and Cost Management Pricing Calculator | 37 | 1 | 0 |
| [`bcm-recommended-actions`](models/bcm-recommended-actions.json) | AWS Billing and Cost Management Recommended Actions | 1 | 0 | 0 |
| [`bedrock-agent-runtime`](models/bedrock-agent-runtime.json) | Agents for Amazon Bedrock Runtime | 29 | 13 | 0 |
| [`bedrock-agent`](models/bedrock-agent.json) | Agents for Amazon Bedrock | 86 | 38 | 5 |
| [`bedrock-agentcore-control`](models/bedrock-agentcore-control.json) | Amazon Bedrock AgentCore Control | 181 | 254 | 36 |
| [`bedrock-agentcore`](models/bedrock-agentcore.json) | Amazon Bedrock AgentCore | 79 | 86 | 13 |
| [`bedrock-data-automation-runtime`](models/bedrock-data-automation-runtime.json) | Runtime for Amazon Bedrock Data Automation | 6 | 4 | 0 |
| [`bedrock-data-automation`](models/bedrock-data-automation.json) | Data Automation for Amazon Bedrock | 27 | 18 | 0 |
| [`bedrock-runtime`](models/bedrock-runtime.json) | Amazon Bedrock Runtime | 8 | 12 | 0 |
| [`bedrock`](models/bedrock.json) | Amazon Bedrock | 133 | 62 | 0 |
| [`billing`](models/billing.json) | AWS Billing | 34 | 22 | 0 |
| [`billingconductor`](models/billingconductor.json) | AWSBillingConductor | 34 | 9 | 0 |
| [`braket`](models/braket.json) | Braket | 17 | 3 | 0 |
| [`budgets`](models/budgets.json) | AWS Budgets | 28 | 18 | 17 |
| [`ce`](models/ce.json) | AWS Cost Explorer Service | 47 | 8 | 2 |
| [`chatbot`](models/chatbot.json) | AWS Chatbot | 34 | 0 | 0 |
| [`chime-sdk-identity`](models/chime-sdk-identity.json) | Amazon Chime SDK Identity | 30 | 0 | 0 |
| [`chime-sdk-media-pipelines`](models/chime-sdk-media-pipelines.json) | Amazon Chime SDK Media Pipelines | 31 | 0 | 0 |
| [`chime-sdk-meetings`](models/chime-sdk-meetings.json) | Amazon Chime SDK Meetings | 16 | 0 | 0 |
| [`chime-sdk-messaging`](models/chime-sdk-messaging.json) | Amazon Chime SDK Messaging | 51 | 0 | 0 |
| [`chime-sdk-voice`](models/chime-sdk-voice.json) | Amazon Chime SDK Voice | 86 | 100 | 0 |
| [`chime`](models/chime.json) | Amazon Chime | 62 | 0 | 0 |
| [`cleanrooms`](models/cleanrooms.json) | AWS Clean Rooms Service | 103 | 53 | 1 |
| [`cleanroomsml`](models/cleanroomsml.json) | AWS Clean Rooms ML | 59 | 18 | 0 |
| [`cloud9`](models/cloud9.json) | AWS Cloud9 | 13 | 0 | 0 |
| [`cloudcontrol`](models/cloudcontrol.json) | AWS Cloud Control API | 9 | 0 | 0 |
| [`clouddirectory`](models/clouddirectory.json) | Amazon CloudDirectory | 66 | 0 | 0 |
| [`cloudextensions`](models/cloudextensions.json) | AWS Cloud Extensions | 16 | 1 | 1 |
| [`cloudformation`](models/cloudformation.json) | AWS CloudFormation | 107 | 33 | 9 |
| [`cloudfront-keyvaluestore`](models/cloudfront-keyvaluestore.json) | Amazon CloudFront KeyValueStore | 6 | 0 | 0 |
| [`cloudfront`](models/cloudfront.json) | Amazon CloudFront | 173 | 34 | 1 |
| [`cloudhsmv2`](models/cloudhsmv2.json) | AWS CloudHSM V2 | 18 | 1 | 1 |
| [`cloudsearch`](models/cloudsearch.json) | Amazon CloudSearch | 26 | 0 | 0 |
| [`cloudsearchdomain`](models/cloudsearchdomain.json) | Amazon CloudSearch Domain | 3 | 0 | 0 |
| [`cloudtrail-data`](models/cloudtrail-data.json) | AWS CloudTrail Data Service | 1 | 0 | 0 |
| [`cloudtrail`](models/cloudtrail.json) | AWS CloudTrail | 62 | 7 | 0 |
| [`cloudwatch`](models/cloudwatch.json) | Amazon CloudWatch | 63 | 41 | 7 |
| [`cloudwatchomni`](models/cloudwatchomni.json) | CloudWatch Omni | 90 | 1 | 49 |
| [`coda-access`](models/coda-access.json) | AWS IAM CODA Access | 1 | 1 | 1 |
| [`coda`](models/coda.json) | AWS IAM CODA | 37 | 1 | 1 |
| [`codeartifact`](models/codeartifact.json) | CodeArtifact | 49 | 0 | 0 |
| [`codebuild`](models/codebuild.json) | AWS CodeBuild | 59 | 6 | 3 |
| [`codecatalyst`](models/codecatalyst.json) | Amazon CodeCatalyst | 38 | 0 | 0 |
| [`codecommit`](models/codecommit.json) | AWS CodeCommit | 81 | 1 | 0 |
| [`codeconnections`](models/codeconnections.json) | AWS CodeConnections | 27 | 4 | 0 |
| [`codeguru-reviewer`](models/codeguru-reviewer.json) | Amazon CodeGuru Reviewer | 16 | 0 | 0 |
| [`codeguru-security`](models/codeguru-security.json) | Amazon CodeGuru Security | 13 | 0 | 0 |
| [`codeguruprofiler`](models/codeguruprofiler.json) | Amazon CodeGuru Profiler | 23 | 0 | 0 |
| [`codepipeline`](models/codepipeline.json) | AWS CodePipeline | 44 | 0 | 0 |
| [`codestar-connections`](models/codestar-connections.json) | AWS CodeStar connections | 27 | 0 | 0 |
| [`codestar-notifications`](models/codestar-notifications.json) | AWS CodeStar Notifications | 13 | 0 | 0 |
| [`cognito-identity`](models/cognito-identity.json) | Amazon Cognito Identity | 23 | 0 | 0 |
| [`cognito-idp`](models/cognito-idp.json) | Amazon Cognito Identity Provider | 153 | 78 | 0 |
| [`cognito-sync`](models/cognito-sync.json) | Amazon Cognito Sync | 17 | 0 | 0 |
| [`comprehend`](models/comprehend.json) | Amazon Comprehend | 85 | 0 | 0 |
| [`comprehendmedical`](models/comprehendmedical.json) | AWS Comprehend Medical | 25 | 0 | 0 |
| [`compute-optimizer-automation`](models/compute-optimizer-automation.json) | Compute Optimizer Automation | 27 | 17 | 0 |
| [`compute-optimizer`](models/compute-optimizer.json) | AWS Compute Optimizer | 28 | 10 | 4 |
| [`configservice`](models/configservice.json) | AWS Config | 104 | 32 | 0 |
| [`configure`](models/configure.json) | CLI utility | 12 | 4 | 0 |
| [`connect-contact-lens`](models/connect-contact-lens.json) | Amazon Connect Contact Lens | 1 | 7 | 5 |
| [`connect`](models/connect.json) | Amazon Connect Service | 405 | 190 | 23 |
| [`connectcampaigns`](models/connectcampaigns.json) | AmazonConnectCampaignService | 22 | 0 | 0 |
| [`connectcampaignsv2`](models/connectcampaignsv2.json) | AmazonConnectCampaignServiceV2 | 37 | 10 | 0 |
| [`connectcases`](models/connectcases.json) | Amazon Connect Cases | 47 | 69 | 52 |
| [`connecthealth`](models/connecthealth.json) | Connect Health | 22 | 1 | 0 |
| [`connectparticipant`](models/connectparticipant.json) | Amazon Connect Participant Service | 11 | 3 | 0 |
| [`connectscheduling`](models/connectscheduling.json) | Amazon Connect Scheduling | 6 | 1 | 0 |
| [`context`](models/context.json) | AWS Context | 51 | 1 | 1 |
| [`continuum`](models/continuum.json) | AWS Continuum | 84 | 1 | 83 |
| [`controlcatalog`](models/controlcatalog.json) | AWS Control Catalog | 6 | 4 | 0 |
| [`controltower`](models/controltower.json) | AWS Control Tower | 28 | 2 | 0 |
| [`cost-optimization-hub`](models/cost-optimization-hub.json) | Cost Optimization Hub | 8 | 2 | 0 |
| [`credentialbroker-control`](models/credentialbroker-control.json) | AWS IAM CredentialBroker Control | 17 | 1 | 1 |
| [`credentialbroker`](models/credentialbroker.json) | AWS IAM CredentialBroker | 4 | 1 | 1 |
| [`cur`](models/cur.json) | AWS Cost and Usage Report Service | 7 | 0 | 0 |
| [`customer-profiles`](models/customer-profiles.json) | Amazon Connect Customer Profiles | 124 | 62 | 16 |
| [`databrew`](models/databrew.json) | AWS Glue DataBrew | 44 | 0 | 0 |
| [`dataexchange`](models/dataexchange.json) | AWS Data Exchange | 37 | 6 | 0 |
| [`datapipeline`](models/datapipeline.json) | AWS Data Pipeline | 20 | 0 | 0 |
| [`datasync`](models/datasync.json) | AWS DataSync | 53 | 27 | 0 |
| [`datazone`](models/datazone.json) | Amazon DataZone | 196 | 131 | 25 |
| [`dax`](models/dax.json) | Amazon DynamoDB Accelerator (DAX) | 21 | 0 | 0 |
| [`ddb`](models/ddb.json) | CLI utility | 2 | 0 | 0 |
| [`deadline`](models/deadline.json) | AWSDeadlineCloud | 137 | 121 | 6 |
| [`deploy`](models/deploy.json) | AWS CodeDeploy | 49 | 9 | 9 |
| [`detective`](models/detective.json) | Amazon Detective | 29 | 0 | 0 |
| [`devicefarm`](models/devicefarm.json) | AWS Device Farm | 77 | 8 | 0 |
| [`devops-agent`](models/devops-agent.json) | AWS DevOps Agent Service | 64 | 1 | 10 |
| [`devops-guru`](models/devops-guru.json) | Amazon DevOps Guru | 31 | 0 | 0 |
| [`directconnect`](models/directconnect.json) | AWS Direct Connect | 69 | 27 | 0 |
| [`discovery`](models/discovery.json) | AWS Application Discovery Service | 26 | 0 | 0 |
| [`dlm`](models/dlm.json) | Amazon Data Lifecycle Manager | 9 | 11 | 9 |
| [`dms`](models/dms.json) | AWS Database Migration Service | 136 | 10 | 0 |
| [`docdb-elastic`](models/docdb-elastic.json) | Amazon DocumentDB Elastic Clusters | 19 | 0 | 0 |
| [`docdb`](models/docdb.json) | Amazon DocumentDB with MongoDB compatibility | 58 | 10 | 0 |
| [`drs`](models/drs.json) | Elastic Disaster Recovery Service | 69 | 44 | 2 |
| [`ds-data`](models/ds-data.json) | AWS Directory Service Data | 17 | 0 | 0 |
| [`ds`](models/ds.json) | AWS Directory Service | 81 | 0 | 0 |
| [`dsql`](models/dsql.json) | Amazon Aurora DSQL | 22 | 19 | 13 |
| [`dynamodb`](models/dynamodb.json) | Amazon DynamoDB | 70 | 28 | 0 |
| [`dynamodbstreams`](models/dynamodbstreams.json) | Amazon DynamoDB Streams | 4 | 3 | 0 |
| [`ebs`](models/ebs.json) | Amazon Elastic Block Store | 6 | 0 | 0 |
| [`ec2-instance-connect`](models/ec2-instance-connect.json) | AWS EC2 Instance Connect | 4 | 0 | 0 |
| [`ec2`](models/ec2.json) | Amazon Elastic Compute Cloud | 922 | 373 | 93 |
| [`ecr-public`](models/ecr-public.json) | Amazon Elastic Container Registry Public | 44 | 49 | 49 |
| [`ecr`](models/ecr.json) | Amazon Elastic Container Registry | 65 | 16 | 10 |
| [`ecs`](models/ecs.json) | Amazon EC2 Container Service | 99 | 99 | 1 |
| [`efs`](models/efs.json) | Amazon Elastic File System | 29 | 2 | 2 |
| [`eks-auth`](models/eks-auth.json) | Amazon EKS Auth | 1 | 3 | 0 |
| [`eks`](models/eks.json) | Amazon Elastic Kubernetes Service | 81 | 44 | 8 |
| [`elasticache`](models/elasticache.json) | Amazon ElastiCache | 81 | 21 | 0 |
| [`elasticbeanstalk`](models/elasticbeanstalk.json) | AWS Elastic Beanstalk | 50 | 6 | 0 |
| [`elb-proxy`](models/elb-proxy.json) | Elastic Load Balancing for Envoy | 21 | 1 | 1 |
| [`elb`](models/elb.json) | Elastic Load Balancing | 32 | 0 | 0 |
| [`elbv2`](models/elbv2.json) | Elastic Load Balancing | 56 | 5 | 3 |
| [`elementalinference`](models/elementalinference.json) | AWS Elemental Inference | 38 | 1 | 1 |
| [`emr-containers`](models/emr-containers.json) | Amazon EMR Containers | 28 | 13 | 2 |
| [`emr-serverless`](models/emr-serverless.json) | EMR Serverless | 22 | 14 | 0 |
| [`emr`](models/emr.json) | Amazon EMR | 74 | 21 | 2 |
| [`endusermessaging`](models/endusermessaging.json) | AWS End User Messaging | 36 | 1 | 7 |
| [`entityresolution`](models/entityresolution.json) | AWS EntityResolution | 38 | 2 | 0 |
| [`es`](models/es.json) | Amazon Elasticsearch Service | 52 | 12 | 6 |
| [`events`](models/events.json) | Amazon EventBridge | 58 | 2 | 0 |
| [`eventsv2`](models/eventsv2.json) | Amazon EventBridgeV2 | 29 | 1 | 0 |
| [`evs`](models/evs.json) | Amazon Elastic VMware Service | 24 | 19 | 1 |
| [`firehose`](models/firehose.json) | Amazon Kinesis Firehose | 12 | 2 | 0 |
| [`fis`](models/fis.json) | AWS Fault Injection Simulator | 26 | 0 | 0 |
| [`fms`](models/fms.json) | Firewall Management Service | 42 | 0 | 0 |
| [`forecast`](models/forecast.json) | Amazon Forecast Service | 63 | 0 | 0 |
| [`forecastquery`](models/forecastquery.json) | Amazon Forecast Query Service | 2 | 0 | 0 |
| [`frauddetector`](models/frauddetector.json) | Amazon Fraud Detector | 73 | 0 | 0 |
| [`freetier`](models/freetier.json) | AWS Free Tier | 5 | 0 | 0 |
| [`fsx`](models/fsx.json) | Amazon FSx | 68 | 34 | 33 |
| [`gamelift`](models/gamelift.json) | Amazon GameLift | 122 | 40 | 0 |
| [`gameliftstreams`](models/gameliftstreams.json) | Amazon GameLift Streams | 35 | 16 | 0 |
| [`geo-maps`](models/geo-maps.json) | Amazon Location Service Maps V2 | 5 | 5 | 0 |
| [`geo-places`](models/geo-places.json) | Amazon Location Service Places V2 | 7 | 27 | 0 |
| [`geo-routes`](models/geo-routes.json) | Amazon Location Service Routes V2 | 5 | 21 | 0 |
| [`glacier`](models/glacier.json) | Amazon Glacier | 35 | 0 | 0 |
| [`globalaccelerator`](models/globalaccelerator.json) | AWS Global Accelerator | 56 | 1 | 0 |
| [`glue`](models/glue.json) | AWS Glue | 318 | 145 | 27 |
| [`grafana`](models/grafana.json) | Amazon Managed Grafana | 25 | 6 | 0 |
| [`greengrass`](models/greengrass.json) | AWS Greengrass | 92 | 0 | 0 |
| [`greengrassv2`](models/greengrassv2.json) | AWS IoT Greengrass V2 | 29 | 0 | 0 |
| [`groundstation`](models/groundstation.json) | AWS Ground Station | 42 | 21 | 3 |
| [`guardduty`](models/guardduty.json) | Amazon GuardDuty | 100 | 46 | 0 |
| [`health`](models/health.json) | AWS Health APIs and Notifications | 27 | 27 | 0 |
| [`healthlake`](models/healthlake.json) | Amazon HealthLake | 30 | 34 | 0 |
| [`history`](models/history.json) | CLI utility | 2 | 0 | 0 |
| [`iam-toolbox`](models/iam-toolbox.json) | IAM Toolbox | 3 | 1 | 1 |
| [`iam`](models/iam.json) | AWS Identity and Access Management | 215 | 59 | 32 |
| [`identitystore`](models/identitystore.json) | AWS SSO Identity Store | 22 | 39 | 0 |
| [`imagebuilder`](models/imagebuilder.json) | EC2 Image Builder | 78 | 32 | 0 |
| [`importexport`](models/importexport.json) | AWS Import/Export | 6 | 0 | 0 |
| [`inspector-scan`](models/inspector-scan.json) | Inspector Scan | 1 | 2 | 2 |
| [`inspector`](models/inspector.json) | Amazon Inspector | 37 | 0 | 0 |
| [`inspector2`](models/inspector2.json) | Inspector2 | 87 | 65 | 1 |
| [`interconnect`](models/interconnect.json) | Interconnect | 18 | 1 | 3 |
| [`internetmonitor`](models/internetmonitor.json) | Amazon CloudWatch Internet Monitor | 16 | 0 | 0 |
| [`invoicing`](models/invoicing.json) | AWS Invoicing | 22 | 33 | 12 |
| [`iot-data`](models/iot-data.json) | AWS IoT Data Plane | 11 | 3 | 0 |
| [`iot-jobs-data`](models/iot-jobs-data.json) | AWS IoT Jobs Data Plane | 5 | 0 | 0 |
| [`iot-managed-integrations`](models/iot-managed-integrations.json) | Managed integrations for AWS IoT Device Management | 83 | 18 | 0 |
| [`iot`](models/iot.json) | AWS IoT | 268 | 11 | 0 |
| [`iotdeviceadvisor`](models/iotdeviceadvisor.json) | AWS IoT Core Device Advisor | 14 | 0 | 0 |
| [`iotfleetwise`](models/iotfleetwise.json) | AWS IoT FleetWise | 57 | 0 | 0 |
| [`iotsecuretunneling`](models/iotsecuretunneling.json) | AWS IoT Secure Tunneling | 8 | 0 | 0 |
| [`iotsitewise`](models/iotsitewise.json) | AWS IoT SiteWise | 156 | 95 | 11 |
| [`iottwinmaker`](models/iottwinmaker.json) | AWS IoT TwinMaker | 40 | 0 | 0 |
| [`iotwireless`](models/iotwireless.json) | AWS IoT Wireless | 107 | 4 | 0 |
| [`ivs-realtime`](models/ivs-realtime.json) | Amazon Interactive Video Service RealTime | 40 | 11 | 0 |
| [`ivs`](models/ivs.json) | Amazon Interactive Video Service | 46 | 33 | 0 |
| [`ivschat`](models/ivschat.json) | Amazon Interactive Video Service Chat | 17 | 0 | 0 |
| [`kafka`](models/kafka.json) | Managed Streaming for Kafka | 73 | 47 | 0 |
| [`kafkaconnect`](models/kafkaconnect.json) | Managed Streaming for Kafka Connect | 21 | 12 | 0 |
| [`kendra-ranking`](models/kendra-ranking.json) | Amazon Kendra Intelligent Ranking | 9 | 0 | 0 |
| [`kendra`](models/kendra.json) | AWSKendraFrontendService | 66 | 0 | 0 |
| [`keyspaces`](models/keyspaces.json) | Amazon Keyspaces | 19 | 6 | 0 |
| [`keyspacesstreams`](models/keyspacesstreams.json) | Amazon Keyspaces Streams | 4 | 2 | 0 |
| [`kinesis-video-archived-media`](models/kinesis-video-archived-media.json) | Amazon Kinesis Video Streams Archived Media | 6 | 0 | 0 |
| [`kinesis-video-media`](models/kinesis-video-media.json) | Amazon Kinesis Video Streams Media | 1 | 0 | 0 |
| [`kinesis-video-signaling`](models/kinesis-video-signaling.json) | Amazon Kinesis Video Signaling Channels | 2 | 0 | 0 |
| [`kinesis-video-webrtc-storage`](models/kinesis-video-webrtc-storage.json) | Amazon Kinesis Video WebRTC Storage | 2 | 0 | 0 |
| [`kinesis`](models/kinesis.json) | Amazon Kinesis | 59 | 95 | 0 |
| [`kinesisanalytics`](models/kinesisanalytics.json) | Amazon Kinesis Analytics | 20 | 0 | 0 |
| [`kinesisanalyticsv2`](models/kinesisanalyticsv2.json) | Amazon Kinesis Analytics | 41 | 13 | 0 |
| [`kinesisvideo`](models/kinesisvideo.json) | Amazon Kinesis Video Streams | 32 | 0 | 0 |
| [`kms`](models/kms.json) | AWS Key Management Service | 56 | 27 | 0 |
| [`lakeformation`](models/lakeformation.json) | AWS Lake Formation | 72 | 21 | 3 |
| [`lambda-core`](models/lambda-core.json) | AWS Lambda Core | 24 | 1 | 0 |
| [`lambda-microvms`](models/lambda-microvms.json) | Lambda MicroVMs | 24 | 1 | 0 |
| [`lambda-web`](models/lambda-web.json) | Lambda Web | 27 | 1 | 0 |
| [`lambda`](models/lambda.json) | AWS Lambda | 106 | 88 | 15 |
| [`launch-wizard`](models/launch-wizard.json) | AWS Launch Wizard | 15 | 11 | 0 |
| [`lex-runtime`](models/lex-runtime.json) | Amazon Lex Runtime Service | 5 | 0 | 0 |
| [`lexv2-models`](models/lexv2-models.json) | Amazon Lex Model Building V2 | 115 | 17 | 0 |
| [`lexv2-runtime`](models/lexv2-runtime.json) | Amazon Lex Runtime V2 | 5 | 0 | 0 |
| [`license-manager-linux-subscriptions`](models/license-manager-linux-subscriptions.json) | AWS License Manager Linux Subscriptions | 11 | 0 | 0 |
| [`license-manager-user-subscriptions`](models/license-manager-user-subscriptions.json) | AWS License Manager User Subscriptions | 17 | 1 | 0 |
| [`license-manager`](models/license-manager.json) | AWS License Manager | 62 | 8 | 0 |
| [`lightsail`](models/lightsail.json) | Amazon Lightsail | 168 | 40 | 0 |
| [`location`](models/location.json) | Amazon Location Service | 65 | 5 | 0 |
| [`login`](models/login.json) | CLI utility | standalone | 0 | 0 |
| [`logout`](models/logout.json) | CLI utility | standalone | 0 | 0 |
| [`logs`](models/logs.json) | Amazon CloudWatch Logs | 115 | 68 | 4 |
| [`m2`](models/m2.json) | AWSMainframeModernization | 37 | 0 | 0 |
| [`machinelearning`](models/machinelearning.json) | Amazon Machine Learning | 32 | 0 | 0 |
| [`macie2`](models/macie2.json) | Amazon Macie 2 | 82 | 1 | 0 |
| [`mailmanager`](models/mailmanager.json) | MailManager | 60 | 20 | 8 |
| [`managedblockchain-query`](models/managedblockchain-query.json) | Amazon Managed Blockchain Query | 9 | 0 | 0 |
| [`managedblockchain`](models/managedblockchain.json) | Amazon Managed Blockchain | 27 | 0 | 0 |
| [`marketplace-agreement`](models/marketplace-agreement.json) | AWS Marketplace Agreement Service | 36 | 56 | 13 |
| [`marketplace-catalog`](models/marketplace-catalog.json) | AWS Marketplace Catalog Service | 16 | 13 | 4 |
| [`marketplace-deployment`](models/marketplace-deployment.json) | AWS Marketplace Deployment Service | 8 | 4 | 0 |
| [`marketplace-discovery`](models/marketplace-discovery.json) | AWS Marketplace Discovery | 14 | 1 | 18 |
| [`marketplace-entitlement`](models/marketplace-entitlement.json) | AWS Marketplace Entitlement Service | 1 | 2 | 0 |
| [`marketplace-reporting`](models/marketplace-reporting.json) | AWS Marketplace Reporting Service | 8 | 7 | 7 |
| [`marketplacecommerceanalytics`](models/marketplacecommerceanalytics.json) | AWS Marketplace Commerce Analytics | 1 | 0 | 0 |
| [`mediaconnect`](models/mediaconnect.json) | AWS MediaConnect | 117 | 74 | 0 |
| [`mediaconvert`](models/mediaconvert.json) | AWS Elemental MediaConvert | 33 | 72 | 0 |
| [`medialive`](models/medialive.json) | AWS Elemental MediaLive | 145 | 60 | 7 |
| [`mediapackage-vod`](models/mediapackage-vod.json) | AWS Elemental MediaPackage VOD | 17 | 0 | 0 |
| [`mediapackage`](models/mediapackage.json) | AWS Elemental MediaPackage | 18 | 0 | 0 |
| [`mediapackagev2`](models/mediapackagev2.json) | AWS Elemental MediaPackage v2 | 31 | 32 | 0 |
| [`mediastore-data`](models/mediastore-data.json) | AWS Elemental MediaStore Data Plane | 5 | 0 | 0 |
| [`mediastore`](models/mediastore.json) | AWS Elemental MediaStore | 21 | 0 | 0 |
| [`mediatailor`](models/mediatailor.json) | AWS MediaTailor | 48 | 32 | 9 |
| [`medical-imaging`](models/medical-imaging.json) | AWS Health Imaging | 18 | 6 | 0 |
| [`memorydb`](models/memorydb.json) | Amazon MemoryDB | 45 | 0 | 0 |
| [`meteringmarketplace`](models/meteringmarketplace.json) | AWSMarketplace Metering | 4 | 8 | 0 |
| [`mgh`](models/mgh.json) | AWS Migration Hub | 21 | 0 | 0 |
| [`mgn`](models/mgn.json) | Application Migration Service | 106 | 61 | 1 |
| [`migration-hub-refactor-spaces`](models/migration-hub-refactor-spaces.json) | AWS Migration Hub Refactor Spaces | 24 | 0 | 0 |
| [`migrationhub-config`](models/migrationhub-config.json) | AWS Migration Hub Config | 4 | 0 | 0 |
| [`migrationhuborchestrator`](models/migrationhuborchestrator.json) | AWS Migration Hub Orchestrator | 31 | 0 | 0 |
| [`migrationhubstrategy`](models/migrationhubstrategy.json) | Migration Hub Strategy Recommendations | 22 | 0 | 0 |
| [`mpa`](models/mpa.json) | AWS Multi-party Approval | 22 | 7 | 0 |
| [`mq`](models/mq.json) | AmazonMQ | 25 | 18 | 0 |
| [`mturk`](models/mturk.json) | Amazon Mechanical Turk | 39 | 0 | 0 |
| [`mwaa-serverless`](models/mwaa-serverless.json) | AmazonMWAAServerless | 16 | 7 | 6 |
| [`mwaa`](models/mwaa.json) | AmazonMWAA | 11 | 6 | 0 |
| [`neptune-graph`](models/neptune-graph.json) | Amazon Neptune Graph | 45 | 18 | 16 |
| [`neptune`](models/neptune.json) | Amazon Neptune | 73 | 17 | 0 |
| [`neptunedata`](models/neptunedata.json) | Amazon NeptuneData | 48 | 7 | 0 |
| [`network-firewall`](models/network-firewall.json) | AWS Network Firewall | 73 | 97 | 1 |
| [`network-security-manager`](models/network-security-manager.json) | AWS Network Security Manager Customer API | 48 | 1 | 0 |
| [`networkflowmonitor`](models/networkflowmonitor.json) | Network Flow Monitor | 35 | 12 | 0 |
| [`networkmanager`](models/networkmanager.json) | AWS Network Manager | 132 | 61 | 28 |
| [`networkmonitor`](models/networkmonitor.json) | Amazon CloudWatch Network Monitor | 12 | 0 | 0 |
| [`notifications`](models/notifications.json) | AWS User Notifications | 40 | 11 | 0 |
| [`notificationscontacts`](models/notificationscontacts.json) | AWS User Notifications Contacts | 9 | 0 | 0 |
| [`nova-act`](models/nova-act.json) | Nova Act Service | 16 | 0 | 0 |
| [`oam`](models/oam.json) | CloudWatch Observability Access Manager | 15 | 0 | 0 |
| [`observabilityadmin`](models/observabilityadmin.json) | CloudWatch Observability Admin Service | 58 | 42 | 3 |
| [`odb`](models/odb.json) | odb | 88 | 80 | 0 |
| [`omics`](models/omics.json) | Amazon Omics | 125 | 25 | 2 |
| [`opensearch`](models/opensearch.json) | Amazon OpenSearch Service | 111 | 66 | 14 |
| [`opensearchmemory`](models/opensearchmemory.json) | Amazon OpenSearch Memory | 22 | 1 | 0 |
| [`opensearchserverless`](models/opensearchserverless.json) | OpenSearch Service Serverless | 54 | 24 | 0 |
| [`organizations`](models/organizations.json) | AWS Organizations | 64 | 11 | 5 |
| [`osis`](models/osis.json) | Amazon OpenSearch Ingestion | 22 | 0 | 0 |
| [`outposts`](models/outposts.json) | AWS Outposts | 45 | 24 | 0 |
| [`partnercentral-account`](models/partnercentral-account.json) | Partner Central Account API | 61 | 45 | 33 |
| [`partnercentral-analytics`](models/partnercentral-analytics.json) | Partner Central Analytics API | 7 | 1 | 1 |
| [`partnercentral-benefits`](models/partnercentral-benefits.json) | Partner Central Benefits API | 17 | 0 | 0 |
| [`partnercentral-channel`](models/partnercentral-channel.json) | Partner Central Channel API | 21 | 16 | 0 |
| [`partnercentral-marketing`](models/partnercentral-marketing.json) | Partner Central Marketing API | 23 | 1 | 0 |
| [`partnercentral-revenue-measurement`](models/partnercentral-revenue-measurement.json) | Partner Central Revenue Measurement API | 19 | 1 | 0 |
| [`partnercentral-selling`](models/partnercentral-selling.json) | Partner Central Selling API | 63 | 60 | 0 |
| [`payment-cryptography-data`](models/payment-cryptography-data.json) | Payment Cryptography Data Plane | 15 | 18 | 8 |
| [`payment-cryptography`](models/payment-cryptography.json) | Payment Cryptography Control Plane | 32 | 14 | 1 |
| [`payments`](models/payments.json) | AWS Payments | 6 | 1 | 0 |
| [`pca-connector-ad`](models/pca-connector-ad.json) | PcaConnectorAd | 25 | 1 | 1 |
| [`pca-connector-scep`](models/pca-connector-scep.json) | Private CA Connector for SCEP | 12 | 3 | 0 |
| [`pcs`](models/pcs.json) | AWS Parallel Computing Service | 19 | 20 | 0 |
| [`personalize-events`](models/personalize-events.json) | Amazon Personalize Events | 5 | 0 | 0 |
| [`personalize-runtime`](models/personalize-runtime.json) | Amazon Personalize Runtime | 3 | 0 | 0 |
| [`personalize`](models/personalize.json) | Amazon Personalize | 71 | 0 | 0 |
| [`pi`](models/pi.json) | AWS Performance Insights | 14 | 4 | 0 |
| [`pinpoint-email`](models/pinpoint-email.json) | Amazon Pinpoint Email Service | 42 | 0 | 0 |
| [`pinpoint-sms-voice-v2`](models/pinpoint-sms-voice-v2.json) | Amazon Pinpoint SMS Voice V2 | 110 | 50 | 2 |
| [`pinpoint-sms-voice`](models/pinpoint-sms-voice.json) | Amazon Pinpoint SMS and Voice Service | 8 | 0 | 0 |
| [`pinpoint`](models/pinpoint.json) | Amazon Pinpoint | 122 | 0 | 0 |
| [`pipes`](models/pipes.json) | Amazon EventBridge Pipes | 10 | 0 | 0 |
| [`polly`](models/polly.json) | Amazon Polly | 16 | 12 | 1 |
| [`pricing-plan-manager`](models/pricing-plan-manager.json) | PricingPlanManager | 9 | 1 | 0 |
| [`pricing`](models/pricing.json) | AWS Price List Service | 5 | 3 | 0 |
| [`qapps`](models/qapps.json) | QApps | 35 | 0 | 0 |
| [`qbusiness`](models/qbusiness.json) | QBusiness | 82 | 0 | 0 |
| [`qconnect`](models/qconnect.json) | Amazon Q Connect | 94 | 44 | 1 |
| [`quicksight`](models/quicksight.json) | Amazon QuickSight | 327 | 213 | 36 |
| [`ram`](models/ram.json) | AWS Resource Access Manager | 36 | 26 | 0 |
| [`rbin`](models/rbin.json) | Amazon Recycle Bin | 10 | 0 | 0 |
| [`rds-data`](models/rds-data.json) | AWS RDS DataService | 5 | 0 | 0 |
| [`rds`](models/rds.json) | Amazon Relational Database Service | 210 | 93 | 53 |
| [`redshift-data`](models/redshift-data.json) | Redshift Data API Service | 12 | 17 | 0 |
| [`redshift-serverless`](models/redshift-serverless.json) | Redshift Serverless | 70 | 19 | 10 |
| [`redshift`](models/redshift.json) | Amazon Redshift | 150 | 20 | 9 |
| [`rekognition`](models/rekognition.json) | Amazon Rekognition | 77 | 1 | 0 |
| [`repostspace`](models/repostspace.json) | AWS re:Post Private | 23 | 0 | 0 |
| [`resiliencehub`](models/resiliencehub.json) | AWS Resilience Hub | 63 | 0 | 0 |
| [`resiliencehubv2`](models/resiliencehubv2.json) | AWS Resilience Hub V2 | 86 | 1 | 30 |
| [`resource-explorer-2`](models/resource-explorer-2.json) | AWS Resource Explorer | 32 | 4 | 0 |
| [`resource-groups`](models/resource-groups.json) | AWS Resource Groups | 23 | 0 | 0 |
| [`resourcegroupstaggingapi`](models/resourcegroupstaggingapi.json) | AWS Resource Groups Tagging API | 9 | 1 | 0 |
| [`rolesanywhere`](models/rolesanywhere.json) | IAM Roles Anywhere | 30 | 34 | 0 |
| [`route53-recovery-cluster`](models/route53-recovery-cluster.json) | Route53 Recovery Cluster | 4 | 0 | 0 |
| [`route53-recovery-control-config`](models/route53-recovery-control-config.json) | AWS Route53 Recovery Control Config | 31 | 0 | 0 |
| [`route53-recovery-readiness`](models/route53-recovery-readiness.json) | AWS Route53 Recovery Readiness | 32 | 0 | 0 |
| [`route53`](models/route53.json) | Amazon Route 53 | 86 | 30 | 4 |
| [`route53domains`](models/route53domains.json) | Amazon Route 53 Domains | 36 | 17 | 0 |
| [`route53globalresolver`](models/route53globalresolver.json) | Amazon Route 53 Global Resolver | 53 | 34 | 0 |
| [`route53profiles`](models/route53profiles.json) | Route 53 Profiles | 17 | 6 | 0 |
| [`route53resolver`](models/route53resolver.json) | Amazon Route 53 Resolver | 73 | 20 | 0 |
| [`rtbfabric`](models/rtbfabric.json) | RTBFabric | 58 | 54 | 0 |
| [`rum`](models/rum.json) | CloudWatch RUM | 20 | 2 | 0 |
| [`s3`](models/s3.json) | CLI utility | 9 | 5 | 1 |
| [`s3api`](models/s3api.json) | Amazon Simple Storage Service | 119 | 53 | 4 |
| [`s3control`](models/s3control.json) | AWS S3 Control | 97 | 14 | 1 |
| [`s3files`](models/s3files.json) | Amazon S3 Files | 22 | 1 | 1 |
| [`s3outposts`](models/s3outposts.json) | Amazon S3 on Outposts | 5 | 0 | 0 |
| [`s3tables`](models/s3tables.json) | Amazon S3 Tables | 64 | 19 | 7 |
| [`s3vectors`](models/s3vectors.json) | Amazon S3 Vectors | 24 | 14 | 2 |
| [`sagemaker-a2i-runtime`](models/sagemaker-a2i-runtime.json) | Amazon Augmented AI Runtime | 5 | 0 | 0 |
| [`sagemaker-edge`](models/sagemaker-edge.json) | Amazon Sagemaker Edge Manager | 3 | 0 | 0 |
| [`sagemaker-featurestore-runtime`](models/sagemaker-featurestore-runtime.json) | Amazon SageMaker Feature Store Runtime | 7 | 3 | 0 |
| [`sagemaker-gateway-runtime`](models/sagemaker-gateway-runtime.json) | Amazon SageMaker Gateway Runtime | 1 | 1 | 0 |
| [`sagemaker-geospatial`](models/sagemaker-geospatial.json) | Amazon SageMaker geospatial capabilities | 19 | 0 | 0 |
| [`sagemaker-inference-router-runtime`](models/sagemaker-inference-router-runtime.json) | Amazon SageMaker Inference Router Runtime | 2 | 1 | 0 |
| [`sagemaker-metrics`](models/sagemaker-metrics.json) | Amazon SageMaker Metrics Service | 2 | 0 | 0 |
| [`sagemaker-runtime`](models/sagemaker-runtime.json) | Amazon SageMaker Runtime | 2 | 6 | 0 |
| [`sagemaker`](models/sagemaker.json) | Amazon SageMaker Service | 467 | 240 | 56 |
| [`sagemakerjobruntime`](models/sagemakerjobruntime.json) | Sagemaker Job Runtime Service | 4 | 1 | 0 |
| [`sagemakertrainingsessionruntime`](models/sagemakertrainingsessionruntime.json) | SageMaker Training Session Runtime | 5 | 1 | 0 |
| [`savingsplans`](models/savingsplans.json) | AWS Savings Plans | 10 | 3 | 0 |
| [`scheduler`](models/scheduler.json) | Amazon EventBridge Scheduler | 12 | 1 | 0 |
| [`schemas`](models/schemas.json) | Schemas | 32 | 0 | 0 |
| [`sdb`](models/sdb.json) | Amazon SimpleDB | 10 | 0 | 0 |
| [`secretsmanager`](models/secretsmanager.json) | AWS Secrets Manager | 26 | 16 | 0 |
| [`security-ir`](models/security-ir.json) | Security Incident Response | 25 | 1 | 1 |
| [`securityagent`](models/securityagent.json) | AWS Security Agent | 97 | 1 | 0 |
| [`securityhub`](models/securityhub.json) | AWS SecurityHub | 124 | 79 | 4 |
| [`securitylake`](models/securitylake.json) | Amazon Security Lake | 31 | 0 | 0 |
| [`serverlessrepo`](models/serverlessrepo.json) | AWSServerlessApplicationRepository | 14 | 0 | 0 |
| [`service-quotas`](models/service-quotas.json) | Service Quotas | 26 | 1 | 0 |
| [`servicecatalog-appregistry`](models/servicecatalog-appregistry.json) | AWS Service Catalog App Registry | 24 | 0 | 0 |
| [`servicecatalog`](models/servicecatalog.json) | AWS Service Catalog | 92 | 1 | 0 |
| [`servicediscovery`](models/servicediscovery.json) | AWS Cloud Map | 30 | 0 | 0 |
| [`ses`](models/ses.json) | Amazon Simple Email Service | 69 | 0 | 0 |
| [`sesv2`](models/sesv2.json) | Amazon Simple Email Service | 122 | 72 | 33 |
| [`shield`](models/shield.json) | AWS Shield | 35 | 0 | 0 |
| [`signer-data`](models/signer-data.json) | AWS Signer Data Plane | 1 | 1 | 0 |
| [`signer`](models/signer.json) | AWS Signer | 20 | 0 | 0 |
| [`signin`](models/signin.json) | AWS Sign-In Service | 16 | 18 | 0 |
| [`signup`](models/signup.json) | CLI utility | standalone | 1 | 0 |
| [`simpledbv2`](models/simpledbv2.json) | Amazon SimpleDB v2 | 4 | 1 | 0 |
| [`snow-device-management`](models/snow-device-management.json) | AWS Snow Device Management | 13 | 0 | 0 |
| [`snowball`](models/snowball.json) | Amazon Import/Export Snowball | 27 | 0 | 0 |
| [`sns`](models/sns.json) | Amazon Simple Notification Service | 42 | 0 | 0 |
| [`socialmessaging`](models/socialmessaging.json) | AWS End User Messaging Social | 41 | 33 | 4 |
| [`sqs`](models/sqs.json) | Amazon Simple Queue Service | 23 | 0 | 0 |
| [`ssm-contacts`](models/ssm-contacts.json) | AWS Systems Manager Incident Manager Contacts | 39 | 0 | 0 |
| [`ssm-guiconnect`](models/ssm-guiconnect.json) | AWS SSM-GUIConnect | 3 | 0 | 0 |
| [`ssm-incidents`](models/ssm-incidents.json) | AWS Systems Manager Incident Manager | 33 | 0 | 0 |
| [`ssm-quicksetup`](models/ssm-quicksetup.json) | AWS Systems Manager QuickSetup | 14 | 0 | 0 |
| [`ssm-sap`](models/ssm-sap.json) | AWS Systems Manager for SAP | 27 | 0 | 0 |
| [`ssm`](models/ssm.json) | Amazon Simple Systems Manager (SSM) | 155 | 40 | 0 |
| [`sso-admin`](models/sso-admin.json) | AWS Single Sign-On Admin | 79 | 13 | 1 |
| [`sso-oidc`](models/sso-oidc.json) | AWS SSO OIDC | 4 | 0 | 0 |
| [`sso`](models/sso.json) | AWS Single Sign-On | 5 | 1 | 0 |
| [`startups`](models/startups.json) | Startups | 1 | 1 | 1 |
| [`stepfunctions`](models/stepfunctions.json) | AWS Step Functions | 37 | 0 | 0 |
| [`storagegateway`](models/storagegateway.json) | AWS Storage Gateway | 97 | 6 | 6 |
| [`sts`](models/sts.json) | AWS Security Token Service | 15 | 25 | 7 |
| [`supplychain`](models/supplychain.json) | AWS Supply Chain | 30 | 0 | 0 |
| [`support-app`](models/support-app.json) | AWS Support App | 10 | 0 | 0 |
| [`support`](models/support.json) | AWS Support | 20 | 28 | 0 |
| [`supportauthz`](models/supportauthz.json) | SupportAuthZ | 11 | 1 | 0 |
| [`sustainability`](models/sustainability.json) | AWS Sustainability | 4 | 1 | 0 |
| [`swf`](models/swf.json) | Amazon Simple Workflow Service | 39 | 0 | 0 |
| [`synthetics`](models/synthetics.json) | Synthetics | 22 | 6 | 0 |
| [`taxsettings`](models/taxsettings.json) | Tax Settings | 16 | 10 | 0 |
| [`textract`](models/textract.json) | Amazon Textract | 38 | 13 | 0 |
| [`timestream-influxdb`](models/timestream-influxdb.json) | Timestream InfluxDB | 24 | 29 | 0 |
| [`timestream-query`](models/timestream-query.json) | Amazon Timestream Query | 15 | 0 | 0 |
| [`timestream-write`](models/timestream-write.json) | Amazon Timestream Write | 19 | 0 | 0 |
| [`transcribe`](models/transcribe.json) | Amazon Transcribe Service | 52 | 18 | 0 |
| [`transfer`](models/transfer.json) | AWS Transfer Family | 73 | 25 | 0 |
| [`translate`](models/translate.json) | Amazon Translate | 19 | 0 | 0 |
| [`trustedadvisor`](models/trustedadvisor.json) | TrustedAdvisor Public API | 12 | 12 | 0 |
| [`update`](models/update.json) | CLI utility | standalone | 1 | 0 |
| [`uxc`](models/uxc.json) | AWS User Experience Customization | 3 | 1 | 0 |
| [`verifiedpermissions`](models/verifiedpermissions.json) | Amazon Verified Permissions | 34 | 23 | 0 |
| [`voice-id`](models/voice-id.json) | Amazon Voice ID | 29 | 0 | 0 |
| [`vpc-lattice`](models/vpc-lattice.json) | Amazon VPC Lattice | 73 | 25 | 7 |
| [`waf-regional`](models/waf-regional.json) | AWS WAF Regional | 81 | 0 | 0 |
| [`waf`](models/waf.json) | AWS WAF | 77 | 0 | 0 |
| [`wafv2`](models/wafv2.json) | AWS WAFV2 | 64 | 35 | 2 |
| [`wellarchitected`](models/wellarchitected.json) | AWS Well-Architected Tool | 113 | 79 | 0 |
| [`wickr`](models/wickr.json) | AWS Wickr Admin API | 52 | 17 | 12 |
| [`wisdom`](models/wisdom.json) | Amazon Connect Wisdom Service | 39 | 0 | 0 |
| [`workdocs`](models/workdocs.json) | Amazon WorkDocs | 44 | 0 | 0 |
| [`workmail`](models/workmail.json) | Amazon WorkMail | 92 | 0 | 0 |
| [`workmailmessageflow`](models/workmailmessageflow.json) | Amazon WorkMail Message Flow | 2 | 0 | 0 |
| [`workspaces-instances`](models/workspaces-instances.json) | Amazon Workspaces Instances | 14 | 10 | 0 |
| [`workspaces-thin-client`](models/workspaces-thin-client.json) | Amazon WorkSpaces Thin Client | 16 | 0 | 0 |
| [`workspaces-web`](models/workspaces-web.json) | Amazon WorkSpaces Web | 75 | 8 | 0 |
| [`workspaces`](models/workspaces.json) | Amazon WorkSpaces | 128 | 54 | 41 |
| [`xray`](models/xray.json) | AWS X-Ray | 38 | 2 | 0 |
