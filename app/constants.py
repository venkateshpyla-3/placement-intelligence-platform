
SKILL_LOOKUP = {

    # =========================
    # Programming Languages
    # =========================
    "python": "Python", "py": "Python", "c": "C", "cpp": "C++", "c++": "C++", "csharp": "C#", "c#": "C#", ".net c#": "C#", "java": "Java", "javascript": "JavaScript", "js": "JavaScript", "typescript": "TypeScript", "go lang": "Go", "golang": "Go",

    "rust": "Rust", "kotlin": "Kotlin", "kt": "Kotlin", "swift": "Swift", "php": "PHP", "ruby": "Ruby", "rb": "Ruby", "scala": "Scala", "r": "R", "matlab": "MATLAB", "perl": "Perl", "dart": "Dart",

    # =========================
    # Databases
    # =========================
    "sql": "SQL", "mysql": "MySQL", "postgres": "PostgreSQL", "postgre": "PostgreSQL", "postgresql": "PostgreSQL", "psql": "PostgreSQL", "sqlite": "SQLite", "mongodb": "MongoDB", "mongo": "MongoDB", "redis": "Redis", "oracle": "Oracle Database", "oracle db": "Oracle Database", "mssql": "Microsoft SQL Server", "sql server": "Microsoft SQL Server", "ms sql": "Microsoft SQL Server",

    "mariadb": "MariaDB", "cassandra": "Apache Cassandra", "apache cassandra": "Apache Cassandra", "dynamodb": "Amazon DynamoDB", "firebase": "Firebase", "firestore": "Cloud Firestore", "neo4j": "Neo4j", "elasticsearch": "Elasticsearch", "elastic": "Elasticsearch", "opensearch": "OpenSearch", "snowflake": "Snowflake", "bigquery": "Google BigQuery", "google bigquery": "Google BigQuery", "redshift": "Amazon Redshift", "cockroachdb": "CockroachDB",

    "clickhouse": "ClickHouse", "timescaledb": "TimescaleDB", "influxdb": "InfluxDB", "couchbase": "Couchbase", "realm": "Realm", "duckdb": "DuckDB", "trino": "Trino", "presto": "Presto",

    # =========================
    # Frontend
    # =========================
    "react": "React", "reactjs": "React", "react.js": "React", "nextjs": "Next.js", "next.js": "Next.js", "angular": "Angular", "angularjs": "AngularJS", "vue": "Vue.js", "vuejs": "Vue.js", "vue.js": "Vue.js", "svelte": "Svelte", "html": "HTML", "html5": "HTML5", "css": "CSS", "css3": "CSS3",

    "tailwind": "Tailwind CSS", "tailwindcss": "Tailwind CSS", "bootstrap": "Bootstrap", "material ui": "Material UI", "mui": "Material UI", "chakra ui": "Chakra UI", "chakraui": "Chakra UI", "sass": "Sass", "scss": "Sass", "jquery": "jQuery", "redux": "Redux", "redux toolkit": "Redux Toolkit", "rtk": "Redux Toolkit", "zustand": "Zustand", "mobx": "MobX",

    "tanstack query": "TanStack Query", "react query": "TanStack Query", "react router": "React Router", "axios": "Axios", "vite": "Vite", "webpack": "Webpack", "babel": "Babel", "lodash": "Lodash", "chart.js": "Chart.js", "chartjs": "Chart.js", "echarts": "Apache ECharts", "apache echarts": "Apache ECharts", "d3": "D3.js", "d3.js": "D3.js", "framer motion": "Framer Motion",

    # =========================
    # Backend
    # =========================
    "node": "Node.js", "nodejs": "Node.js", "node.js": "Node.js", "express": "Express.js", "expressjs": "Express.js", "express.js": "Express.js", "nestjs": "NestJS", "nest.js": "NestJS", "fastapi": "FastAPI", "flask": "Flask", "django": "Django","spring framework": "Spring", "spring boot": "Spring Boot", "springboot": "Spring Boot", "hibernate": "Hibernate",

    "asp.net": "ASP.NET", "asp.net core": "ASP.NET Core", "dotnet": ".NET", ".net": ".NET", ".net core": ".NET Core", "laravel": "Laravel", "symfony": "Symfony", "rails": "Ruby on Rails", "ruby on rails": "Ruby on Rails", "gin": "Gin", "fiber": "Fiber", "echo": "Echo", "actix": "Actix", "rocket": "Rocket", "graphql": "GraphQL",

    "grpc": "gRPC", "rest api": "REST API", "rest apis": "REST API", "restful": "REST API", "restful api": "REST API", "restful apis": "REST API", "openapi": "OpenAPI", "swagger": "Swagger", "postman": "Postman", "insomnia": "Insomnia", "websocket": "WebSocket", "soap": "SOAP",

    # =========================
    # Python Libraries
    # =========================
    "numpy": "NumPy", "pandas": "Pandas", "polars": "Polars", "scipy": "SciPy", "scikit learn": "Scikit-learn", "scikit-learn": "Scikit-learn", "sklearn": "Scikit-learn", "matplotlib": "Matplotlib", "seaborn": "Seaborn", "plotly": "Plotly", "bokeh": "Bokeh", "xgboost": "XGBoost", "lightgbm": "LightGBM", "catboost": "CatBoost", "statsmodels": "Statsmodels",

    "sqlalchemy": "SQLAlchemy", "sql alchemy": "SQLAlchemy", "alembic": "Alembic", "pydantic": "Pydantic", "celery": "Celery", "gunicorn": "Gunicorn", "uvicorn": "Uvicorn", "jinja": "Jinja2", "jinja2": "Jinja2", "httpx": "HTTPX", "requests library": "Requests","python requests": "Requests", "beautifulsoup": "Beautiful Soup", "beautiful soup": "Beautiful Soup", "bs4": "Beautiful Soup", "aiohttp": "aiohttp",

    "scrapy": "Scrapy", "pillow": "Pillow", "pil": "Pillow", "openpyxl": "openpyxl", "pyarrow": "PyArrow", "apache arrow": "Apache Arrow", "dask": "Dask", "modin": "Modin", "vaex": "Vaex", "joblib": "Joblib",

    # =========================
    # AI / ML Frameworks
    # =========================
    "tensorflow": "TensorFlow", "keras": "Keras", "pytorch": "PyTorch", "torchvision": "TorchVision", "huggingface": "Hugging Face", "transformers": "Transformers", "sentence transformers": "Sentence Transformers", "sentence-transformers": "Sentence Transformers", "spacy": "spaCy", "nltk": "NLTK", "opencv": "OpenCV", "cv2": "OpenCV", "onnx": "ONNX",

    "jax": "JAX", "flax": "Flax", "optuna": "Optuna", "hyperopt": "Hyperopt", "ray framework": "Ray", "ray tune": "Ray Tune", "horovod": "Horovod", "gymnasium": "Gymnasium", "openai gym": "OpenAI Gym", "stable baselines3": "Stable-Baselines3", "sb3": "Stable-Baselines3", "mlflow": "MLflow", "dvc": "DVC", "feast": "Feast", "weights and biases": "Weights & Biases",

    "wandb": "Weights & Biases", "streamlit": "Streamlit", "gradio": "Gradio", "chainlit": "Chainlit", "langchain": "LangChain", "llamaindex": "LlamaIndex", "llama index": "LlamaIndex", "haystack": "Haystack", "crewai": "CrewAI", "autogen": "AutoGen", "ollama": "Ollama", "vllm": "vLLM", "lm studio": "LM Studio", "langgraph": "LangGraph",

    # =========================
    # AI Domains / Models
    # =========================
    "machine learning": "Machine Learning", "ml": "Machine Learning", "deep learning": "Deep Learning", "artificial intelligence": "Artificial Intelligence", "ai": "Artificial Intelligence", "computer vision": "Computer Vision", "natural language processing": "Natural Language Processing", "nlp": "Natural Language Processing", "data science": "Data Science", "reinforcement learning": "Reinforcement Learning", "rl": "Reinforcement Learning", "generative ai": "Generative AI", "genai": "Generative AI",

    "cnn": "Convolutional Neural Networks", "cnns": "Convolutional Neural Networks", "convolutional neural network": "Convolutional Neural Networks", "convolutional neural networks": "Convolutional Neural Networks", "rnn": "Recurrent Neural Networks", "recurrent neural network": "Recurrent Neural Networks", "lstm": "Long Short-Term Memory", "gru": "GRU", "bert": "BERT", "gpt": "GPT", "transformer models": "Transformer Models", "transformer architecture": "Transformer Models", "llm": "Large Language Models", "large language model": "Large Language Models", "large language models": "Large Language Models", "rag": "Retrieval-Augmented Generation",

    "retrieval augmented generation": "Retrieval-Augmented Generation", "tf-idf": "TF-IDF", "word2vec": "Word2Vec", "doc2vec": "Doc2Vec", "glove": "GloVe", "semantic search": "Semantic Search", "transfer learning": "Transfer Learning", "fine tuning": "Model Fine-Tuning", "fine-tuning": "Model Fine-Tuning",

    # =========================
    # Version Control / OS
    # =========================
    "git": "Git", "github": "GitHub", "gitlab": "GitLab", "bitbucket": "Bitbucket", "svn": "Apache Subversion", "linux": "Linux", "ubuntu": "Ubuntu", "bash": "Bash", "shell scripting": "Shell Scripting", "powershell": "PowerShell", "unix": "Unix", "windows": "Windows", "macos": "macOS", "zsh": "Zsh",


    # =========================
    # Cloud Platforms (AWS)
    # =========================
    "aws": "Amazon Web Services", "amazon web services": "Amazon Web Services", "ec2": "Amazon EC2", "s3": "Amazon S3", "lambda": "AWS Lambda", "iam": "AWS IAM", "rds": "Amazon RDS", "cloudformation": "AWS CloudFormation", "cloudwatch": "Amazon CloudWatch", "vpc": "Amazon VPC", "ecr": "Amazon ECR", "ecs": "Amazon ECS", "eks": "Amazon EKS", "route53": "Amazon Route 53", "api gateway": "Amazon API Gateway",

    "cloudfront": "Amazon CloudFront", "aurora": "Amazon Aurora", "elasticache": "Amazon ElastiCache", "alb": "Application Load Balancer", "application load balancer": "Application Load Balancer", "nlb": "Network Load Balancer", "network load balancer": "Network Load Balancer", "aws waf": "AWS WAF", "secrets manager": "AWS Secrets Manager", "aws cdk": "AWS CDK", "aws sam": "AWS SAM", "aws glue": "AWS Glue", "athena": "Amazon Athena", "emr": "Amazon EMR", "kinesis": "Amazon Kinesis",

    "eventbridge": "Amazon EventBridge", "sqs": "Amazon SQS", "sns": "Amazon SNS",

    # =========================
    # Microsoft Azure
    # =========================
    "azure": "Microsoft Azure", "microsoft azure": "Microsoft Azure", "azure devops": "Azure DevOps", "azure functions": "Azure Functions", "azure storage": "Azure Storage", "azure sql": "Azure SQL Database", "cosmos db": "Azure Cosmos DB", "azure databricks": "Azure Databricks", "azure monitor": "Azure Monitor", "azure key vault": "Azure Key Vault", "key vault": "Azure Key Vault", "aks": "Azure Kubernetes Service", "azure kubernetes service": "Azure Kubernetes Service", "azure app service": "Azure App Service", "app service": "Azure App Service",

    "azure blob storage": "Azure Blob Storage", "blob storage": "Azure Blob Storage", "azure data factory": "Azure Data Factory", "data factory": "Azure Data Factory", "adf": "Azure Data Factory", "azure synapse": "Azure Synapse Analytics", "azure synapse analytics": "Azure Synapse Analytics", "azure container registry": "Azure Container Registry", "acr": "Azure Container Registry", "azure service bus": "Azure Service Bus", "event hubs": "Azure Event Hubs",

    # =========================
    # Google Cloud Platform
    # =========================
    "gcp": "Google Cloud Platform", "google cloud": "Google Cloud Platform", "cloud run": "Cloud Run", "cloud functions": "Cloud Functions", "compute engine": "Compute Engine", "cloud sql": "Cloud SQL", "cloud pubsub": "Cloud Pub/Sub", "pubsub": "Cloud Pub/Sub", "pub/sub": "Cloud Pub/Sub", "gke": "Google Kubernetes Engine", "bigtable": "Cloud Bigtable", "vertex ai": "Vertex AI", "artifact registry": "Artifact Registry", "cloud build": "Cloud Build", "dataproc": "Dataproc",

    "dataflow": "Dataflow", "cloud composer": "Cloud Composer", "secret manager": "Google Secret Manager",

    # =========================
    # DevOps & Containers
    # =========================
    "docker": "Docker", "docker compose": "Docker Compose", "kubernetes": "Kubernetes", "k8s": "Kubernetes", "helm": "Helm", "helmfile": "Helmfile", "terraform": "Terraform", "terragrunt": "Terragrunt", "ansible": "Ansible", "jenkins": "Jenkins", "github actions": "GitHub Actions", "gitlab ci": "GitLab CI", "gitlab ci/cd": "GitLab CI", "circleci": "CircleCI", "travis ci": "Travis CI",

    "argocd": "Argo CD", "argo cd": "Argo CD", "argo workflows": "Argo Workflows", "argo events": "Argo Events", "fluxcd": "FluxCD", "flux cd": "FluxCD", "tekton": "Tekton", "skaffold": "Skaffold", "podman": "Podman", "minikube": "Minikube", "kind": "Kind", "k3s": "K3s", "microk8s": "MicroK8s", "openshift": "OpenShift", "rancher": "Rancher",

    # =========================
    # Monitoring & Observability
    # =========================
    "prometheus": "Prometheus", "grafana": "Grafana", "grafana loki": "Grafana Loki", "loki": "Grafana Loki", "grafana tempo": "Grafana Tempo", "tempo": "Grafana Tempo", "jaeger": "Jaeger", "zipkin": "Zipkin", "opentelemetry": "OpenTelemetry", "open telemetry": "OpenTelemetry", "datadog": "Datadog", "new relic": "New Relic", "newrelic": "New Relic", "dynatrace": "Dynatrace", "sentry": "Sentry",

    # =========================
    # Messaging & Streaming
    # =========================
    "kafka": "Apache Kafka", "apache kafka": "Apache Kafka", "kafka streams": "Kafka Streams", "rabbitmq": "RabbitMQ", "apache pulsar": "Apache Pulsar", "pulsar": "Apache Pulsar", "mqtt": "MQTT", "amqp": "AMQP", "apache thrift": "Apache Thrift", "thrift": "Apache Thrift", "protobuf": "Protocol Buffers", "asyncapi": "AsyncAPI", "webhooks": "Webhooks", "webrtc": "WebRTC",

    # =========================
    # Data Engineering
    # =========================
    "apache spark": "Apache Spark", "spark": "Apache Spark", "pyspark": "PySpark", "apache airflow": "Apache Airflow", "airflow": "Apache Airflow", "apache beam": "Apache Beam", "apache flink": "Apache Flink", "flink": "Apache Flink", "apache hadoop": "Apache Hadoop", "hadoop": "Apache Hadoop", "hdfs": "HDFS", "apache hive": "Apache Hive", "dbt": "dbt",

    "delta lake": "Delta Lake", "apache iceberg": "Apache Iceberg", "iceberg": "Apache Iceberg", "apache hudi": "Apache Hudi", "hudi": "Apache Hudi", "apache calcite": "Apache Calcite", "calcite": "Apache Calcite", "airbyte": "Airbyte", "fivetran": "Fivetran", "mage": "Mage", "mage ai": "Mage AI", "starrocks": "StarRocks", "apache pinot": "Apache Pinot", "pinot": "Apache Pinot", "etl": "ETL",

    # =========================
    # Vector Databases & Search
    # =========================
    "vector database": "Vector Database", "vector db": "Vector Database", "pinecone": "Pinecone", "weaviate": "Weaviate", "qdrant": "Qdrant", "milvus": "Milvus", "chromadb": "ChromaDB", "chroma": "ChromaDB", "faiss": "FAISS", "annoy": "Annoy", "hnsw": "HNSW",

    # =========================
    # LLM Ecosystem
    # =========================
    "openai": "OpenAI", "anthropic": "Anthropic", "claude": "Claude", "gemini": "Google Gemini", "mistral": "Mistral AI", "llama.cpp": "llama.cpp", "llamacpp": "llama.cpp", "deepspeed": "DeepSpeed", "tensorrt": "TensorRT", "triton inference server": "Triton Inference Server", "triton server": "Triton Inference Server", "bitsandbytes": "bitsandbytes", "peft": "PEFT", "lora": "LoRA", "qlora": "QLoRA",

    "dspy": "DSPy", "litellm": "LiteLLM", "instructor": "Instructor", "openrouter": "OpenRouter", "langsmith": "LangSmith", "langfuse": "Langfuse", "langserve": "LangServe", "sentencepiece": "SentencePiece", "tiktoken": "tiktoken", "flashattention": "FlashAttention", "accelerate": "Hugging Face Accelerate", "trl": "TRL", "trlx": "TRLX", "outlines": "Outlines", "guidance": "Guidance",

    # =========================
    # MLOps
    # =========================
    "kubeflow": "Kubeflow", "bentoml": "BentoML", "kserve": "KServe", "evidently": "Evidently AI", "evidently ai": "Evidently AI", "great expectations": "Great Expectations", "deepchecks": "Deepchecks", "cleanlab": "Cleanlab", "whylogs": "whylogs", "whylabs": "WhyLabs", "mlserver": "MLServer", "torchserve": "TorchServe", "ray serve": "Ray Serve", "autotrain": "AutoTrain", "autogluon": "AutoGluon",

    # =========================
    # Mobile Development
    # =========================
    "flutter": "Flutter", "react native": "React Native", "android studio": "Android Studio", "android sdk": "Android SDK", "jetpack compose": "Jetpack Compose", "swiftui": "SwiftUI", "xcode": "Xcode", "expo framework": "Expo",  "expo cli": "Expo",  "expo go": "Expo", "xamarin": "Xamarin", "ionic": "Ionic", "capacitor": "Capacitor", "retrofit": "Retrofit", "volley": "Volley", "room database": "Room Database",

    # =========================
    # Security
    # =========================
    "jwt": "JWT", "oauth": "OAuth", "oauth2": "OAuth 2.0", "saml": "SAML", "openid connect": "OpenID Connect", "oidc": "OpenID Connect", "keycloak": "Keycloak", "auth0": "Auth0", "okta": "Okta", "kerberos": "Kerberos", "ldap": "LDAP", "openssl": "OpenSSL", "owasp": "OWASP", "rbac": "Role-Based Access Control", "abac": "Attribute-Based Access Control",

    # =========================
    # Testing
    # =========================
    "pytest": "pytest", "junit": "JUnit", "junit5": "JUnit 5", "nunit": "NUnit", "testng": "TestNG", "jest": "Jest", "mocha": "Mocha", "chai": "Chai", "vitest": "Vitest", "karma": "Karma", "cypress": "Cypress", "playwright": "Playwright", "selenium": "Selenium", "apache jmeter": "Apache JMeter", "jmeter": "Apache JMeter",

    "k6": "k6", "locust": "Locust", "robot framework": "Robot Framework", "cucumber": "Cucumber", "mockito": "Mockito", "wiremock": "WireMock", "pact": "Pact", "rest assured": "REST Assured", "testcontainers": "Testcontainers",

    # =========================
    # Build Tools & Package Managers
    # =========================
    "npm": "npm", "yarn": "Yarn", "pnpm": "pnpm", "gradle": "Gradle", "maven": "Apache Maven", "apache maven": "Apache Maven", "ant": "Apache Ant", "bazel": "Bazel", "cmake": "CMake","makefile": "Make", "gnu make": "Make", "meson": "Meson", "conan": "Conan", "vcpkg": "vcpkg", "poetry": "Poetry",

    "pipenv": "Pipenv", "ruff": "Ruff", "black formatter": "Black", "python black": "Black", "isort": "isort", "pylint": "Pylint", "mypy": "mypy", "eslint": "ESLint", "prettier": "Prettier", "sonarqube": "SonarQube", "sonarlint": "SonarLint",

    # =========================
    # Collaboration & Productivity
    # =========================
    "jira": "Jira", "confluence": "Confluence", "slack": "Slack", "microsoft teams": "Microsoft Teams", "ms teams": "Microsoft Teams", "trello": "Trello", "notion": "Notion", "figma": "Figma", "miro": "Miro", "lucidchart": "Lucidchart", "draw.io": "draw.io", "diagrams.net": "draw.io",

    # =========================
    # Deployment Platforms
    # =========================
    "render.com": "Render", "render platform": "Render", "vercel": "Vercel", "netlify": "Netlify", "railway": "Railway", "fly.io": "Fly.io", "flyio": "Fly.io", "cloudflare": "Cloudflare", "supabase": "Supabase", "appwrite": "Appwrite", "hasura": "Hasura", "strapi": "Strapi", "directus": "Directus", "contentful": "Contentful", "payload cms": "Payload CMS", "payloadcms": "Payload CMS",

    # =========================
    # Payments & Authentication Providers
    # =========================
    "stripe": "Stripe", "razorpay": "Razorpay", "paypal": "PayPal", "twilio": "Twilio", "sendgrid": "SendGrid", "mailgun": "Mailgun", "resend": "Resend", "clerk auth": "Clerk", "clerk.dev": "Clerk", "clerkjs": "Clerk", "firebase auth": "Firebase Authentication", "supabase auth": "Supabase Authentication",

    "dsa": "Data Structures and Algorithms", "data structures and algorithms": "Data Structures and Algorithms", "data structures": "Data Structures and Algorithms", "data structure": "Data Structures and Algorithms", "algorithms": "Data Structures and Algorithms", "algorithm": "Data Structures and Algorithms", 

    "dbms": "Database Management Systems", "oops": "Object-Oriented Programming", "oop": "Object-Oriented Programming", "object oriented programming": "Object-Oriented Programming", "os": "Operating Systems", "operating systems": "Operating Systems", "cn": "Computer Networks", "computer networks": "Computer Networks", "system design": "System Design", "agile": "Agile",

    "lld": "Low-Level Design", "high level design": "High-Level Design", "hld": "High-Level Design", "design patterns": "Design Patterns", "solid principles": "SOLID Principles", "solid design principles": "SOLID Principles", "dry": "DRY Principle", "kiss": "KISS Principle", "yagni": "YAGNI Principle", "clean architecture": "Clean Architecture", "hexagonal architecture": "Hexagonal Architecture", "onion architecture": "Onion Architecture", "domain driven design": "Domain-Driven Design", "ddd": "Domain-Driven Design", "cqrs": "CQRS", "event sourcing": "Event Sourcing",

    "microservices": "Microservices", "distributed systems": "Distributed Systems", "distributed computing": "Distributed Computing", "parallel computing": "Parallel Computing", "concurrency": "Concurrency", "multithreading": "Multithreading", "multiprocessing": "Multiprocessing", "asyncio": "asyncio", "socket programming": "Socket Programming", "functional programming": "Functional Programming", "mvc": "Model-View-Controller", "mvvm": "Model-View-ViewModel", "mvp": "Model-View-Presenter", "repository pattern": "Repository Pattern",

    "exploratory data analysis": "Exploratory Data Analysis", "eda": "Exploratory Data Analysis", "data cleaning": "Data Cleaning", "data cleansing": "Data Cleaning", "data preprocessing": "Data Preprocessing", "preprocessing": "Data Preprocessing", "data processing": "Data Processing", "data visualization": "Data Visualization", "data warehousing": "Data Warehousing", "data warehouse": "Data Warehousing", "dimensional modeling": "Dimensional Modeling", "star schema": "Star Schema", "snowflake schema": "Snowflake Schema", "olap": "OLAP",

    "zig": "Zig", "fortran": "Fortran", "cobol": "COBOL", "elixir": "Elixir", "erlang": "Erlang", "clojure": "Clojure", "f#": "F#", "haskell": "Haskell", "ocaml": "OCaml", "lua": "Lua", "groovy": "Groovy", "julia": "Julia", "nim": "Nim", "crystal": "Crystal", "solidity": "Solidity",

    "yugabytedb": "YugabyteDB", "tidb": "TiDB", "greenplum": "Greenplum", "memcached": "Memcached", "hazelcast": "Hazelcast", "ehcache": "Ehcache",

    "quarkus": "Quarkus", "micronaut": "Micronaut", "vert.x": "Vert.x", "spring mvc": "Spring MVC", "spring security": "Spring Security", "spring data jpa": "Spring Data JPA", "spring cloud": "Spring Cloud", "mybatis": "MyBatis", "jakarta ee": "Jakarta EE", "java ee": "Java EE", "servlet": "Java Servlet", "jsp": "JavaServer Pages",

    "typeorm": "TypeORM", "type orm": "TypeORM", "sequelize": "Sequelize", "mongoose": "Mongoose", "prisma": "Prisma", "prisma orm": "Prisma", "drizzle": "Drizzle ORM", "knex": "Knex.js", "knexjs": "Knex.js", "objection.js": "Objection.js",

    "formik": "Formik", "yup": "Yup", "zod": "Zod", "react hook form": "React Hook Form", "reacthookform": "React Hook Form", "swr": "SWR", "tanstack router": "TanStack Router", "nextauth": "NextAuth.js", "animejs": "Anime.js", "gsap": "GSAP",

    "docling": "Docling", "easyocr": "EasyOCR", "paddleocr": "PaddleOCR", "rapidocr": "RapidOCR", "layoutparser": "LayoutParser", "pix2text": "Pix2Text", "nougat": "Nougat", "surya": "Surya OCR", "fastembed": "FastEmbed", "unsloth": "Unsloth",

    "http": "HTTP", "https": "HTTPS", "dns": "DNS", "ssh": "SSH", "tcp": "TCP", "udp": "UDP", "cors": "CORS", "csrf": "CSRF", "nginx": "NGINX",

    "json": "JSON", "xml": "XML", "yaml": "YAML", "toml": "TOML", "csv": "CSV", "parquet": "Apache Parquet", "avro": "Apache Avro", "orc": "Apache ORC",

    "rich python": "Rich", "rich library": "Rich", "typer": "Typer", "loguru": "Loguru", "orjson": "orjson", "ujson": "ujson", "python-dotenv": "python-dotenv", "dotenv": "python-dotenv", "faker": "Faker", "tenacity": "Tenacity", "watchdog": "Watchdog",

    "etl pipelines": "ETL", "elt": "ELT", "data modeling": "Data Modeling", "feature store": "Feature Store", "data governance": "Data Governance", "data quality": "Data Quality", "master data management": "Master Data Management", "mdm": "Master Data Management", "metadata management": "Metadata Management", "data lineage": "Data Lineage",

    "prompt engineering": "Prompt Engineering", "context engineering": "Context Engineering", "agentic ai": "Agentic AI", "ai agents": "AI Agents", "multi agent systems": "Multi-Agent Systems", "vector search": "Vector Search", "embedding models": "Embedding Models", "reranking": "Reranking", "cross encoder": "Cross Encoder", "knowledge graphs": "Knowledge Graphs",

    "api integration": "API Integration", "responsive web design": "Responsive Web Design", "responsive design": "Responsive Web Design", "software testing": "Software Testing", "unit testing": "Unit Testing", "integration testing": "Integration Testing", "end to end testing": "End-to-End Testing", "e2e testing": "End-to-End Testing", "ci/cd": "CI/CD", "continuous integration": "Continuous Integration",

    "async programming": "Asynchronous Programming", "event driven architecture": "Event-Driven Architecture", "message queues": "Message Queues", "api documentation": "API Documentation", "json schema": "JSON Schema", "openapi specification": "OpenAPI Specification",

    "tableau": "Tableau", "power bi": "Power BI", "looker": "Looker", "qlik sense": "Qlik Sense", "apache superset": "Apache Superset", "superset": "Apache Superset",

    "dashboarding": "Dashboard Development", "dashboard development": "Dashboard Development", "reporting": "Business Reporting", "kpi reporting": "KPI Reporting", "kpi": "Key Performance Indicators", "key performance indicators": "Key Performance Indicators", "business intelligence": "Business Intelligence", "forecasting": "Business Forecasting", "descriptive analytics": "Descriptive Analytics", "diagnostic analytics": "Diagnostic Analytics", "predictive analytics": "Predictive Analytics", "prescriptive analytics": "Prescriptive Analytics",

    "ms excel": "Microsoft Excel", "microsoft excel": "Microsoft Excel", "google sheets": "Google Sheets", "spreadsheets": "Spreadsheet Analysis", "advanced excel": "Advanced Excel", "pivot table": "Pivot Tables", "pivot tables": "Pivot Tables", "vlookup": "VLOOKUP", "xlookup": "XLOOKUP", "power query": "Power Query", "power pivot": "Power Pivot", "excel macros": "Excel Macros", "vba": "VBA", "visual basic for applications": "VBA"


}


SECTION_HEADERS = {
    "skills": [
        "skills",
        "technical skills",
        "technical skills and interests",
        "key skills",
        "core competencies",
        "technical proficiencies",
        "tools and technologies",
        "technologies"
    ],
    "projects": [
        "projects",
        "academic projects",
        "personal projects",
        "relevant projects"
    ],
    "experience": [
        "experience",
        "work experience",
        "professional experience",
        "internship",
        "internships",
        "employment history"
    ],
    "education": [
        "education",
        "academic background",
        "qualifications",
        "academic qualifications"
    ],
    "others": [
        "certifications",
        "certificates",
        "achievements",
        "awards",
        "positions of responsibility",
        "leadership",
        "extracurricular activities",
        "activities",
        "languages",
        "interests",
        "hobbies",
        "summary",
        "profile",
        "objective",
        "publications",
        "volunteer experience"
    ]
}