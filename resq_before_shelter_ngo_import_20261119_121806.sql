--
-- PostgreSQL database dump
--

\restrict Zbhh2mIapQDu7efx4l5KI8eAbciwaBaqpwv82LbtAM9U3wXWcWmYMbWvSlnlkOr

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: facilities; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.facilities (
    id integer NOT NULL,
    external_id character varying(150),
    name character varying(255) NOT NULL,
    facility_type character varying(50) NOT NULL,
    state character varying(100) NOT NULL,
    district character varying(100) NOT NULL,
    address text NOT NULL,
    phone character varying(100) NOT NULL,
    latitude double precision,
    longitude double precision,
    status character varying(50) NOT NULL,
    source character varying(100) NOT NULL,
    source_url character varying(500) NOT NULL,
    last_verified_at timestamp without time zone,
    created_at timestamp without time zone NOT NULL
);


ALTER TABLE public.facilities OWNER TO postgres;

--
-- Name: facilities_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.facilities_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.facilities_id_seq OWNER TO postgres;

--
-- Name: facilities_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.facilities_id_seq OWNED BY public.facilities.id;


--
-- Name: inventory_items; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.inventory_items (
    id integer NOT NULL,
    item character varying(255) NOT NULL,
    available integer NOT NULL,
    in_use integer NOT NULL,
    reserved integer NOT NULL,
    icon character varying(50) NOT NULL,
    created_at timestamp without time zone NOT NULL
);


ALTER TABLE public.inventory_items OWNER TO postgres;

--
-- Name: inventory_items_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.inventory_items_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.inventory_items_id_seq OWNER TO postgres;

--
-- Name: inventory_items_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.inventory_items_id_seq OWNED BY public.inventory_items.id;


--
-- Name: mission_applications; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.mission_applications (
    id integer NOT NULL,
    mission_id integer NOT NULL,
    volunteer_id integer NOT NULL,
    status character varying(30) NOT NULL,
    applied_at timestamp without time zone NOT NULL
);


ALTER TABLE public.mission_applications OWNER TO postgres;

--
-- Name: mission_applications_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.mission_applications_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.mission_applications_id_seq OWNER TO postgres;

--
-- Name: mission_applications_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.mission_applications_id_seq OWNED BY public.mission_applications.id;


--
-- Name: missions; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.missions (
    id integer NOT NULL,
    title character varying(255) NOT NULL,
    location character varying(255) NOT NULL,
    task text NOT NULL,
    mission_date character varying(50) NOT NULL,
    capacity integer NOT NULL,
    organization character varying(255) NOT NULL,
    status character varying(30) NOT NULL,
    created_by integer NOT NULL,
    created_at timestamp without time zone NOT NULL,
    latitude double precision,
    longitude double precision
);


ALTER TABLE public.missions OWNER TO postgres;

--
-- Name: missions_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.missions_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.missions_id_seq OWNER TO postgres;

--
-- Name: missions_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.missions_id_seq OWNED BY public.missions.id;


--
-- Name: notifications; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.notifications (
    id integer NOT NULL,
    kind character varying(50) NOT NULL,
    title character varying(255) NOT NULL,
    location character varying(255) NOT NULL,
    description text NOT NULL,
    unread boolean NOT NULL,
    created_at timestamp without time zone NOT NULL,
    user_id integer
);


ALTER TABLE public.notifications OWNER TO postgres;

--
-- Name: notifications_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.notifications_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.notifications_id_seq OWNER TO postgres;

--
-- Name: notifications_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.notifications_id_seq OWNED BY public.notifications.id;


--
-- Name: reports_emergency; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.reports_emergency (
    id integer NOT NULL,
    full_name character varying(255) NOT NULL,
    phone character varying(50) NOT NULL,
    location character varying(255) NOT NULL,
    disaster_type character varying(100) NOT NULL,
    description text NOT NULL,
    photo_path character varying(500),
    video_path character varying(500),
    latitude double precision NOT NULL,
    longitude double precision NOT NULL,
    status character varying(50) NOT NULL,
    created_at timestamp without time zone NOT NULL
);


ALTER TABLE public.reports_emergency OWNER TO postgres;

--
-- Name: reports_emergency_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.reports_emergency_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.reports_emergency_id_seq OWNER TO postgres;

--
-- Name: reports_emergency_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.reports_emergency_id_seq OWNED BY public.reports_emergency.id;


--
-- Name: resource_requests; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.resource_requests (
    id integer NOT NULL,
    item character varying(255) NOT NULL,
    quantity integer NOT NULL,
    notes text NOT NULL,
    created_at timestamp without time zone NOT NULL
);


ALTER TABLE public.resource_requests OWNER TO postgres;

--
-- Name: resource_requests_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.resource_requests_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.resource_requests_id_seq OWNER TO postgres;

--
-- Name: resource_requests_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.resource_requests_id_seq OWNED BY public.resource_requests.id;


--
-- Name: users; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.users (
    id integer NOT NULL,
    email character varying(255) NOT NULL,
    password_hash character varying(255) NOT NULL,
    role character varying(50) NOT NULL,
    full_name character varying(255) NOT NULL,
    phone character varying(50) NOT NULL,
    organization character varying(255) NOT NULL,
    role_label character varying(100) NOT NULL,
    created_at timestamp without time zone NOT NULL,
    address character varying(255) DEFAULT ''::character varying NOT NULL
);


ALTER TABLE public.users OWNER TO postgres;

--
-- Name: users_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.users_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.users_id_seq OWNER TO postgres;

--
-- Name: users_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.users_id_seq OWNED BY public.users.id;


--
-- Name: facilities id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.facilities ALTER COLUMN id SET DEFAULT nextval('public.facilities_id_seq'::regclass);


--
-- Name: inventory_items id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.inventory_items ALTER COLUMN id SET DEFAULT nextval('public.inventory_items_id_seq'::regclass);


--
-- Name: mission_applications id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.mission_applications ALTER COLUMN id SET DEFAULT nextval('public.mission_applications_id_seq'::regclass);


--
-- Name: missions id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.missions ALTER COLUMN id SET DEFAULT nextval('public.missions_id_seq'::regclass);


--
-- Name: notifications id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.notifications ALTER COLUMN id SET DEFAULT nextval('public.notifications_id_seq'::regclass);


--
-- Name: reports_emergency id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.reports_emergency ALTER COLUMN id SET DEFAULT nextval('public.reports_emergency_id_seq'::regclass);


--
-- Name: resource_requests id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.resource_requests ALTER COLUMN id SET DEFAULT nextval('public.resource_requests_id_seq'::regclass);


--
-- Name: users id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users ALTER COLUMN id SET DEFAULT nextval('public.users_id_seq'::regclass);


--
-- Data for Name: facilities; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.facilities (id, external_id, name, facility_type, state, district, address, phone, latitude, longitude, status, source, source_url, last_verified_at, created_at) FROM stdin;
2098	11-01030012	HOSPITAL ENCHE' BESAR HAJJAH\n KHALSOM	hospital	JOHOR	KLUANG	KM 5, JLN KOTA TINGGI, 86000		2.00732	103.3472	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.440774	2026-11-18 04:02:03.47239
2099	11-01040013	HOSPITAL KOTA TINGGI	hospital	JOHOR	KOTA TINGGI	JALAN TUN HABAH, 81900		1.73505	103.89951	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.44273	2026-11-18 04:02:03.472399
2100	11-01050014	HOSPITAL MERSING	hospital	JOHOR	MERSING	JALAN ISMAIL, 86800		2.4297	103.84528	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.444008	2026-11-18 04:02:03.472403
2101	11-01060015	HOSPITAL PAKAR SULTANAH \nFATIMAH, MUAR	hospital	JOHOR	MUAR	JALAN SALLEH, 84000		2.05717	102.57492	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.445178	2026-11-18 04:02:03.472405
2102	11-01070016	HOSPITAL PONTIAN	hospital	JOHOR	PONTIAN	JALAN ALSAGOFF, 82000		1.4991	103.38515	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.446303	2026-11-18 04:02:03.472409
2103	11-01080017	HOSPITAL SEGAMAT	hospital	JOHOR	SEGAMAT	KM 6 JALAN GENUANG, 85000		2.49479	102.85883	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.447398	2026-11-18 04:02:03.472412
2104	11-01020400	HOSPITAL SULTAN ISMAIL JOHOR\n BAHRU	hospital	JOHOR	JOHOR BAHRU	JALAN PERSIARAN MUTIARA EMAS UTAMA, TAMAN MOUNT AUSTIN, 81100		1.54839	103.79097	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.448441	2026-11-18 04:02:03.472417
2105	11-01020010	HOSPITAL SULTANAH AMINAH, \nJOHOR BAHRU	hospital	JOHOR	JOHOR BAHRU	HOSPITAL SULTANAH AMINAH, JOHOR BAHRU, 80100		1.45991	103.74499	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.44953	2026-11-18 04:02:03.472423
2106	11-01010011	HOSPITAL SULTANAH NORA \nISMAIL	hospital	JOHOR	BATU PAHAT	JALAN KORMA, TAMAN SOGA, 83000		1.83775	102.94102	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.450687	2026-11-18 04:02:03.472428
2107	11-01100018	HOSPITAL TANGKAK	hospital	JOHOR	TANGKAK	JALAN HOSPITAL, TANGKAK MUAR, 84900		2.27234	102.54702	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.451887	2026-11-18 04:02:03.472431
2108	11-01090019	HOSPITAL TEMENGGONG SERI \nMAHARAJA TUN IBRAHIM, KULAI	hospital	JOHOR	KULAIJAYA	HOSPITAL TEMENGGONG SERI MAHARAJA TUN IBRAHIM, 81000		1.64084	103.62325	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.453108	2026-11-18 04:02:03.472434
2109	11-01021181	HOSPITAL PASIR GUDANG	hospital	JOHOR	JOHOR BAHRU	JALAN PUNCAK 1, 81700 PASIR GUDANG, JOHOR, 81700		1.515529526	103.8615475	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.454474	2026-11-18 04:02:03.472436
2110	11-02010014	HOSPITAL BALING	hospital	KEDAH	BALING	BALING, 09100 BALING, KEDAH, 09100		5.677995	100.925816	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.455755	2026-11-18 04:02:03.472438
2111	11-02110504	HOSPITAL PENDANG	hospital	KEDAH	PENDANG	KAMPUNG MANGGOL PAUH, 06700 PENDANG, KEDAH, 06700		5.97785	100.48487	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.456832	2026-11-18 04:02:03.472441
2112	11-02030085	HOSPITAL SULTANAH BAHIYAH	hospital	KEDAH	KOTA SETAR	KM 6, JLN LANGGAR, 05460		6.148825051	100.406368	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.457957	2026-11-18 04:02:03.472443
2113	11-02040020	HOSPITAL SULTAN ABDUL HALIM	hospital	KEDAH	KUALA MUDA	JALAN LENCONGAN TIMUR BANDAR AMANJAYA, 08000		5.668432637	100.5163197	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.459087	2026-11-18 04:02:03.472445
2114	11-02050015	HOSPITAL JITRA	hospital	KEDAH	KUBANG PASU	JALAN CHANGLUN, 06000		6.278502668	100.419022	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.460263	2026-11-18 04:02:03.472447
2115	11-02060017	HOSPITAL KULIM	hospital	KEDAH	KULIM	LEBUH TAMAN PERINDUSTRIAN, TAMAN KULIM HI-TECH, 09090 KULIM, KEDAH, 09000		5.393361049	100.5729934	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.461641	2026-11-18 04:02:03.472449
2116	11-02070018	HOSPITAL SULTANAH MALIHA	hospital	KEDAH	LANGKAWI	BUKIT TEKUH, JALAN PADANG MAKSIRAT, 07000		6.325591613	99.79641111	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.463264	2026-11-18 04:02:03.472451
2117	11-02080016	HOSPITAL KUALA NERANG	hospital	KEDAH	PADANG TERAP	KUALA NERANG, 06300		6.25288	100.6097286	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.464729	2026-11-18 04:02:03.472454
2118	11-02100019	HOSPITAL SIK	hospital	KEDAH	SIK	08200 SIK, 08200		5.812219596	100.7269672	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.466403	2026-11-18 04:02:03.472456
2119	11-02110021	HOSPITAL YAN	hospital	KEDAH	YAN	BATU 25 JALAN YAN, 06900		5.820621669	100.3845005	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.467859	2026-11-18 04:02:03.472458
2120	11-03020013	HOSPITAL GUA MUSANG	hospital	KELANTAN	GUA MUSANG	BANDAR BARU, 18300		4.858255	101.954683	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.46925	2026-11-18 04:02:03.47246
2121	11-03030014	HOSPITAL JELI	hospital	KELANTAN	JELI	17600 JELI, 17600		5.701156	101.844461	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.470583	2026-11-18 04:02:03.472462
2122	11-03040012	HOSPITAL RAJA PEREMPUAN ZAINAB II, KOTA BHARU	hospital	KELANTAN	KOTA BHARU	JALAN HOSPITAL, 15000		6.125567	102.245691	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.472035	2026-11-18 04:02:03.472464
2123	11-03050015	HOSPITAL SULTAN ISMAIL PETRA	hospital	KELANTAN	KUALA KRAI	JALAN KOTA BHARU, 18000		5.535636	102.199282	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.473201	2026-11-18 04:02:03.472466
2124	11-03060016	HOSPITAL MACHANG	hospital	KELANTAN	MACHANG	JALAN PASIR PUTEH, 18500		5.763276	102.224921	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.474717	2026-11-18 04:02:03.472468
2125	11-03070017	HOSPITAL PASIR MAS	hospital	KELANTAN	PASIR MAS	JALAN MERANTI, 17000		6.014316	102.119101	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.475809	2026-11-18 04:02:03.47247
2212	11-13170028	HOSPITAL MARUDI	hospital	SARAWAK	MARUDI	JALAN BUNGOR, 98050		4.18083	114.33167	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.586499	2026-11-18 04:02:03.472657
2126	11-03080019	HOSPITAL TENGKU ANIS, PASIR PUTEH	hospital	KELANTAN	PASIR PUTEH	JALAN PASIR PUTEH, 16800		5.832866	102.387502	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.47714	2026-11-18 04:02:03.472472
2127	11-03090018	HOSPITAL TANAH MERAH	hospital	KELANTAN	TANAH MERAH	17500 TANAH MERAH, 17500		5.809696	102.152541	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.478491	2026-11-18 04:02:03.472474
2128	11-03100020	HOSPITAL TUMPAT	hospital	KELANTAN	TUMPAT	JALAN KELABURAN, 16200		6.189896	102.157181	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.479865	2026-11-18 04:02:03.472477
2129	11-03010481	HOSPITAL BACHOK	hospital	KELANTAN	BACHOK	JALAN GUNONG-JELAWAT, KAMPUNG BATOR, 16300		6.005736	102.359137	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.481175	2026-11-18 04:02:03.472479
2130	12-03040296	HOSPITAL UNIVERSITI SAINS MALAYSIA	hospital	KELANTAN	KOTA BHARU	HOSPITAL UNIVERSITI SAINS MALAYSIA, UNIVERSITI SAINS MALAYSIA, KAMPUS KESIHATAN, JALAN RAJA PEREMPUAN ZAINAB 2,  16150 KOTA BHARU, KELANTAN, 16150		6.099613856	102.2805095	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.482464	2026-11-18 04:02:03.472481
2131	11-04010006	HOSPITAL ALOR GAJAH	hospital	MELAKA	ALOR GAJAH	PEJABAT HOSPITAL, HOSPITAL ALOR GAJAH, 78000		2.381015	102.207352	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.483511	2026-11-18 04:02:03.472483
2132	11-04020007	HOSPITAL JASIN	hospital	MELAKA	JASIN	77000 JASIN, 77000		2.304796	102.428502	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.484746	2026-11-18 04:02:03.472485
2133	11-04030005	HOSPITAL MELAKA	hospital	MELAKA	MELAKA TENGAH	JALAN MUFTI HAJI KHALIL, 75400		2.218645	102.260403	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.486106	2026-11-18 04:02:03.472487
2134	12-04030113	94 HOSPITAL ANGKATAN TENTERA KEM TERENDAK	hospital	MELAKA	MELAKA TENGAH	94, HOSPITAL ANGKATAN TENTERA KEM TRENDAK 76200 SUNGAI UDANG MELAKA, 76200		2.288872465	102.0922779	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.487528	2026-11-18 04:02:03.472489
2135	11-05010010	HOSPITAL JELEBU	hospital	NEGERI SEMBILAN	JELEBU	KUALA KLAWANG, 71600		2.950434	102.058889	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.48882	2026-11-18 04:02:03.472491
2136	11-05020011	HOSPITAL JEMPOL	hospital	NEGERI SEMBILAN	JEMPOL	BANDAR SERI JEMPOL, 72120		2.903466	102.40637	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.490291	2026-11-18 04:02:03.472494
2137	11-05030014	HOSPITAL TUANKU AMPUAN NAJIHAH, KUALA PILAH	hospital	NEGERI SEMBILAN	KUALA PILAH	KM 3 JALAN MELANG, 72000		2.733345	102.23188	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.49148	2026-11-18 04:02:03.472496
2138	11-05040012	HOSPITAL PORT DICKSON	hospital	NEGERI SEMBILAN	PORT DICKSON	KM 11, JALAN PANTAI, SIRUSA, 71050		2.477803	101.855201	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.492971	2026-11-18 04:02:03.472498
2139	11-05050297	HOSPITAL REMBAU	hospital	NEGERI SEMBILAN	REMBAU	JALAN DATO' UNDANG HAJI MUHAMAD SHARIP, CHEMBONG, 71300		2.599772	102.07251	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.494179	2026-11-18 04:02:03.4725
2140	11-05060009	HOSPITAL TUANKU JA'AFAR, SEREMBAN	hospital	NEGERI SEMBILAN	SEREMBAN	JALAN RASAH, 70300		2.709764	101.94472	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.495486	2026-11-18 04:02:03.472502
2141	11-05070013	HOSPITAL TAMPIN	hospital	NEGERI SEMBILAN	TAMPIN	JALAN HAJI AHMAD ZAINUDDIN, 73000		2.47134	102.228335	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.496725	2026-11-18 04:02:03.472504
2142	12-05070188	HOSPITAL TENTERA DARAT GEMAS	hospital	NEGERI SEMBILAN	GEMAS	HOSPITAL TENTERA DARAT KEM SYED SIRAJUDDIN 73400 GEMAS NEGERI SEMBILAN, 73400		2.575043029	102.5721258	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.498017	2026-11-18 04:02:03.472506
2143	11-06010014	HOSPITAL BENTONG	hospital	PAHANG	BENTONG	28700 BENTONG, 28700		3.526144	101.906347	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.499156	2026-11-18 04:02:03.472508
2144	11-06030015	HOSPITAL SULTANAH HAJJAH KALSOM	hospital	PAHANG	CAMERON HIGHLANDS	HOSPITAL SULTANAH HAJJAH KALSOM, PERSIARAN DAYANG ENDAH, CAMERON HIGHLANDS, 39000		4.466803	101.390673	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.500226	2026-11-18 04:02:03.47251
2145	11-06040017	HOSPITAL JERANTUT	hospital	PAHANG	JERANTUT	27000 JERANTUT, 27000		3.929246	102.360706	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.501703	2026-11-18 04:02:03.472512
2146	11-06050013	HOSPITAL TENGKU AMPUAN AFZAN, KUANTAN	hospital	PAHANG	KUANTAN	JALAN AIR PUTIH, 25100		3.799259	103.321206	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.503069	2026-11-18 04:02:03.472514
2147	11-06060018	HOSPITAL KUALA LIPIS	hospital	PAHANG	LIPIS	27200 KUALA LIPIS, 27200		4.18354	102.05501	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.50476	2026-11-18 04:02:03.472517
2148	11-06070016	HOSPITAL JENGKA	hospital	PAHANG	MARAN	BANDAR TUN ABDUL RAZAK JENGKA, BANDAR PUSAT JENGKA, 26400		3.772436	102.552776	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.50594	2026-11-18 04:02:03.472519
2149	11-06080020	HOSPITAL PEKAN	hospital	PAHANG	PEKAN	26600 PEKAN, 26600		3.503059	103.379757	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.507182	2026-11-18 04:02:03.472521
2150	11-06090021	HOSPITAL RAUB	hospital	PAHANG	RAUB	JALAN TENGKU ABD SAMAD, 27600		3.809944	101.852236	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.508316	2026-11-18 04:02:03.472523
2151	11-06100019	HOSPITAL MUADZAM SHAH	hospital	PAHANG	ROMPIN	26700 MUADZAM SHAH, 26700		3.053089	103.091749	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.509411	2026-11-18 04:02:03.472525
2152	11-06100400	HOSPITAL ROMPIN	hospital	PAHANG	ROMPIN	JALAN KG. KOLAM ROMPIN, 26800		2.794783	103.493657	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.510651	2026-11-18 04:02:03.472527
2153	11-06110022	HOSPITAL SULTAN HJ AHMAD SHAH, TEMERLOH	hospital	PAHANG	TEMERLOH	JALAN MARAN, 28000		3.453936	102.451887	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.511881	2026-11-18 04:02:03.472529
2154	11-06020561	HOSPITAL BERA	hospital	PAHANG	BERA	TAMAN KERAYONG JAYA, 28200 TERIANG, PAHANG, 28200		3.270128	102.449852	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.513149	2026-11-18 04:02:03.472531
2155	12-06050521	SULTAN AHMAD SHAH MEDICAL CENTRE  @ IIUM MEDICAL CENTRE	hospital	PAHANG	KUANTAN	SULTAN AHMAD SHAH MEDICAL CENTRE @IIUM, JALAN SULTAN HAJI AHMAD SHAH, BANDAR INDERA MAHKOTA, 25200 KUANTAN, PAHANG, 25200		3.835275814	103.3049252	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.514351	2026-11-18 04:02:03.472534
2156	11-08010020	HOSPITAL SLIM RIVER	hospital	PERAK	BATANG PADANG	35800 SLIM RIVER, 35800		3.8387897	101.4051714	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.515501	2026-11-18 04:02:03.472536
2157	11-08010023	HOSPITAL TAPAH	hospital	PERAK	BATANG PADANG	JALAN TEMOH, 35000		4.201797	101.2596207	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.516733	2026-11-18 04:02:03.472538
2158	11-08020024	HOSPITAL TELUK INTAN	hospital	PERAK	HILIR PERAK	JALAN CHANGKAT JONG, 36000		4.0046621	101.040375	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.517907	2026-11-18 04:02:03.47254
2159	11-08030014	HOSPITAL GERIK	hospital	PERAK	HULU PERAK	JALAN INTAN, 33300		5.4290267	101.1279216	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.519137	2026-11-18 04:02:03.472542
2160	11-08040017	HOSPITAL PARIT BUNTAR	hospital	PERAK	KERIAN	JALAN SEMPADAN, 34200		5.1316468	100.4836064	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.520487	2026-11-18 04:02:03.472544
2161	11-08050011	HOSPITAL  RAJA PERMAISURI BAINUN	hospital	PERAK	KINTA	JALAN HOSPITAL, 30400		4.6038296	101.0904579	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.521997	2026-11-18 04:02:03.472546
2162	11-08050012	HOSPITAL BATU GAJAH	hospital	PERAK	KINTA	JALAN CHANGKAT, 31000		4.4796609	101.0341831	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.523522	2026-11-18 04:02:03.472548
2163	11-08060016	HOSPITAL KUALA KANGSAR	hospital	PERAK	KUALA KANGSAR	JALAN SULTAN IDRIS SHAH 1, 33000		4.7790663	100.9378919	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.524906	2026-11-18 04:02:03.47255
2164	11-08060021	HOSPITAL SUNGAI SIPUT	hospital	PERAK	KUALA KANGSAR	JALAN FELDA LASAH, 31100		4.8279504	101.057063	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.52607	2026-11-18 04:02:03.472552
2165	11-08070018	HOSPITAL SELAMA	hospital	PERAK	LARUT DAN MATANG	JALAN TAIPING, 34100		5.2131521	100.6888594	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.527319	2026-11-18 04:02:03.472554
2166	11-08070022	HOSPITAL TAIPING	hospital	PERAK	LARUT DAN MATANG	JALAN TAMING SARI, 34000		4.850935	100.737374	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.528706	2026-11-18 04:02:03.472557
2167	11-08080019	HOSPITAL SERI MANJUNG	hospital	PERAK	MANJUNG	32040 SERI MANJUNG, 32040		4.1859387	100.6624601	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.530262	2026-11-18 04:02:03.472559
2168	11-08090013	HOSPITAL SERI ISKANDAR	hospital	PERAK	PERAK TENGAH	LAMBOR KANAN, PARIT, 32900		4.313651	100.910832	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.53141	2026-11-18 04:02:03.472561
2169	11-08110015	HOSPITAL KAMPAR	hospital	PERAK	KAMPAR	JALAN HOSPITAL, 31900		4.3118993	101.1563613	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.532538	2026-11-18 04:02:03.472563
2170	12-08080382	96 HOSPITAL ANGKATAN TENTERA LUMUT	hospital	PERAK	MANJUNG	96 HOSPITAL ANGKATAN TENTERA PANGKALAN TLDM 32100 LUMUT, 32100		4.22249794	100.6172085	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.533816	2026-11-18 04:02:03.472565
2171	11-09010003	HOSPITAL TUANKU FAUZIAH	hospital	PERLIS	KANGAR	PEJABAT PENGARAH, HOSPITAL TUANKU FAUZIAH, JALAN KOLAM, 01000		4.674394	101.1509324	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.535033	2026-11-18 04:02:03.472567
2172	11-07010010	HOSPITAL BALIK PULAU	hospital	PULAU PINANG	BARAT DAYA	BALIK PULAU, 11000		5.350582	100.233089	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.536281	2026-11-18 04:02:03.472569
2173	11-07020014	HOSPITAL SUNGAI BAKAP	hospital	PULAU PINANG	SEBERANG PERAI SELATAN	SUNGAI JAWI, SEBERANG PERAI SELATAN, 14200		5.218512	100.49741	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.537526	2026-11-18 04:02:03.472571
2174	11-07030011	HOSPITAL BUKIT MERTAJAM	hospital	PULAU PINANG	SEBERANG PERAI TENGAH	JALAN KULIM, BUKIT MERTAJAM, 14000		5.359892	100.464599	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.538669	2026-11-18 04:02:03.472573
2175	11-07030013	HOSPITAL SEBERANG JAYA	hospital	PULAU PINANG	SEBERANG PERAI TENGAH	JLN TUN HUSSEIN ONN, PERAI, 13700		5.394912	100.406509	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.539855	2026-11-18 04:02:03.472575
2176	11-07040012	HOSPITAL KEPALA BATAS	hospital	PULAU PINANG	SEBERANG PERAI UTARA	JALAN BERTAM, KEPALA BATAS, 13200		5.51239	100.43688	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.541062	2026-11-18 04:02:03.472578
2177	11-07050009	HOSPITAL PULAU PINANG	hospital	PULAU PINANG	TIMUR LAUT	JALAN RESIDENSI, 10990		5.42021	100.30957	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.542152	2026-11-18 04:02:03.47258
2178	11-12010026	HOSPITAL BEAUFORT	hospital	SABAH	BEAUFORT	PETI SURAT 40, 89807		5.350967	115.740929	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.543387	2026-11-18 04:02:03.472582
2179	11-12020027	HOSPITAL BELURAN	hospital	SABAH	BELURAN	KARUNG BERKUNCI NO. 02, PEKAN BELURAN, 90109		5.892804	117.557788	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.545303	2026-11-18 04:02:03.472584
2180	11-12030029	HOSPITAL KENINGAU	hospital	SABAH	KENINGAU	PETI SURAT 11, 89007		5.34077	116.15946	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.54676	2026-11-18 04:02:03.472586
2181	11-12040030	HOSPITAL KINABATANGAN	hospital	SABAH	KINABATANGAN	W.D.T 200, 90020		5.5853	117.85	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.547976	2026-11-18 04:02:03.472588
2182	11-12050031	HOSPITAL KOTA BELUD	hospital	SABAH	KOTA BELUD	PETI SURAT 159, 89150		6.3457	116.42669	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.549302	2026-11-18 04:02:03.47259
2183	11-12060025	HOSPITAL QUEEN ELIZABETH	hospital	SABAH	KOTA KINABALU	KARUNG BERKUNCI NO. 2029, 88586		5.956588	116.072735	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.550687	2026-11-18 04:02:03.472592
2184	11-12060388	HOSPITAL QUEEN ELIZABETH II	hospital	SABAH	KOTA KINABALU	LORONG BERSATU, OFF JALAN DAMAI LUYANG, 88300		5.966631	116.093759	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.551786	2026-11-18 04:02:03.472595
2185	11-12070032	HOSPITAL KOTA MARUDU	hospital	SABAH	KOTA MARUDU	PETI SURAT 255, 89108		6.45728	116.77499	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.5531	2026-11-18 04:02:03.472597
2186	11-12080033	HOSPITAL KUALA PENYU	hospital	SABAH	KUALA PENYU	W.D.T. 35, 89740		5.5608	115.58533	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.554347	2026-11-18 04:02:03.472599
2187	11-12090034	HOSPITAL KUDAT	hospital	SABAH	KUDAT	PETI SURAT 22, 89057		6.90774	116.83814	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.55554	2026-11-18 04:02:03.472601
2188	11-12100035	HOSPITAL KUNAK	hospital	SABAH	KUNAK	W.D.T. 150, 91209		4.67799	118.23137	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.556851	2026-11-18 04:02:03.472603
2189	11-12110036	HOSPITAL LAHAD DATU	hospital	SABAH	LAHAD DATU	PETI SURAT 60065, 91110		5.02755	118.31443	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.557969	2026-11-18 04:02:03.472605
2190	11-12130037	HOSPITAL PAPAR	hospital	SABAH	PAPAR	PETI SURAT NO. 6, 89607		5.72673	115.92404	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.559127	2026-11-18 04:02:03.472607
2191	11-12150038	HOSPITAL PITAS	hospital	SABAH	PITAS	PETI SURAT 88, 89100		6.71252	117.02924	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.560347	2026-11-18 04:02:03.472609
2192	11-12160039	HOSPITAL RANAU	hospital	SABAH	RANAU	KARUNG BERKUNCI 7, JALAN HOSPITAL, 89300		5.95367	116.67064	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.561615	2026-11-18 04:02:03.472611
2193	11-12170028	HOSPITAL DUCHESS OF KENT	hospital	SABAH	SANDAKAN	KM 3.2, JALAN UTARA, 90000		5.858905	118.102986	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.563307	2026-11-18 04:02:03.472613
2194	11-12180040	HOSPITAL SEMPORNA	hospital	SABAH	SEMPORNA	PETI SURAT 80, 91307		4.483205	118.604336	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.564522	2026-11-18 04:02:03.472615
2195	11-12190041	HOSPITAL SIPITANG	hospital	SABAH	SIPITANG	PETI SURAT 250, 89857		5.09663	115.56287	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.565852	2026-11-18 04:02:03.472617
2196	11-12200042	HOSPITAL TAMBUNAN	hospital	SABAH	TAMBUNAN	PETI SURAT 10, 89657		5.682566	116.370771	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.566989	2026-11-18 04:02:03.47262
2197	11-12210043	HOSPITAL TAWAU	hospital	SABAH	TAWAU	PETI SURAT 67, 91000		4.24924	117.879487	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.568162	2026-11-18 04:02:03.472622
2198	11-12220044	HOSPITAL TENOM	hospital	SABAH	TENOM	PETI SURAT 97, 89907		5.1235	115.94367	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.569413	2026-11-18 04:02:03.472624
2199	11-12240380	HOSPITAL TUARAN	hospital	SABAH	TUARAN	PETI SURAT 996, 89207		6.14395	116.21911	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.570683	2026-11-18 04:02:03.472626
2200	11-13020019	HOSPITAL BAU	hospital	SARAWAK	BAU	BATU 1 Â½,  JALAN BAU-LUNDU, 94000		1.42923	110.1424	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.571924	2026-11-18 04:02:03.472628
2201	11-13040020	HOSPITAL BETONG	hospital	SARAWAK	BETONG	JALAN BETONG, 95707		1.37434	111.57376	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.573139	2026-11-18 04:02:03.47263
2202	11-13050021	HOSPITAL BINTULU	hospital	SARAWAK	BINTULU	JALAN NYABAU, 97000		3.23015	113.10026	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.57425	2026-11-18 04:02:03.472632
2203	11-13060246	HOSPITAL DALAT	hospital	SARAWAK	DALAT	HOSPITAL DALAT, FASA 1, JALAN OYA-DALAT, 96300		2.861584	111.882231	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.575493	2026-11-18 04:02:03.472634
2204	11-13070022	HOSPITAL DARO	hospital	SARAWAK	DARO	JALAN ITOL, 96200		2.51615	111.4333	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.576685	2026-11-18 04:02:03.472636
2205	11-13090023	HOSPITAL KANOWIT	hospital	SARAWAK	KANOWIT	JALAN KANOWIT/ DURIN, 96700		2.102514	112.151932	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.577863	2026-11-18 04:02:03.472638
2206	11-13100024	HOSPITAL KAPIT	hospital	SARAWAK	KAPIT	JALAN MEMORA, 96800		2.0141	112.94297	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.579081	2026-11-18 04:02:03.47264
2207	11-13110018	HOSPITAL UMUM SARAWAK	hospital	SARAWAK	KUCHING	JALAN TUN AHMAD ZAIDI ADRUCE, 93586		1.544093	110.339401	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.580445	2026-11-18 04:02:03.472643
2208	11-13110037	HOSPITAL RAJAH CHARLES BROOKE MEMORIAL	hospital	SARAWAK	KUCHING	BT 13, JALAN PUNCAK BORNEO, KOTA PADAWAN, 93250		1.388962	110.320908	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.581596	2026-11-18 04:02:03.472649
2209	11-13120025	HOSPITAL LAWAS	hospital	SARAWAK	LAWAS	JALAN HOSPITAL, 98850		4.85454	115.4047	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.582794	2026-11-18 04:02:03.472651
2210	11-13130026	HOSPITAL LIMBANG	hospital	SARAWAK	LIMBANG	JALAN PANDARUAN, 98700		4.76468	115.01857	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.583969	2026-11-18 04:02:03.472653
2211	11-13150027	HOSPITAL LUNDU	hospital	SARAWAK	LUNDU	JALAN SEKAMBAL, 94500		1.6719	109.84854	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.585346	2026-11-18 04:02:03.472655
2213	11-13190029	HOSPITAL MIRI	hospital	SARAWAK	MIRI	JALAN CAHAYA, 98000		4.373951	113.998249	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.587773	2026-11-18 04:02:03.47266
2214	11-13200030	HOSPITAL MUKAH	hospital	SARAWAK	MUKAH	JALAN HAJI MOHAMED PAUZI, 96400		2.90217	112.0778	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.589058	2026-11-18 04:02:03.472662
2215	11-13230031	HOSPITAL SARATOK	hospital	SARAWAK	SARATOK	KM 1, JALAN SARATOK, 95400		1.74715	111.3397	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.590196	2026-11-18 04:02:03.472664
2216	11-13240032	HOSPITAL SARIKEI	hospital	SARAWAK	SARIKEI	JALAN RENTAP, 96100		2.13191	111.49267	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.591338	2026-11-18 04:02:03.472666
2217	11-13260033	HOSPITAL SERIAN	hospital	SARAWAK	SERIAN	94700 SERIAN, 94700		1.17676	110.56375	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.592595	2026-11-18 04:02:03.472668
2218	11-13270034	HOSPITAL SIBU	hospital	SARAWAK	SIBU	BATU 5 Â½,  JALAN ULU OYA, 96000		2.297191	111.892144	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.593783	2026-11-18 04:02:03.472671
2219	11-13280035	HOSPITAL SIMUNJAN	hospital	SARAWAK	SIMUNJAN	JALAN GUNUNG NGELI, 94800		1.38258	110.75081	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.594919	2026-11-18 04:02:03.472673
2220	11-13300036	HOSPITAL SRI AMAN	hospital	SARAWAK	SRI AMAN	JALAN HOSPITAL, 95007		1.23401	111.46274	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.596067	2026-11-18 04:02:03.472675
2221	11-10010017	HOSPITAL SELAYANG	hospital	SELANGOR	GOMBAK	LEBUHRAYA SELAYANG-KEPONG, 68100		3.243053	101.647198	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.59719	2026-11-18 04:02:03.472677
2222	11-10010019	HOSPITAL SUNGAI BULUH	hospital	SELANGOR	GOMBAK	JALAN HOSPITAL, 47000		3.220112	101.583028	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.598435	2026-11-18 04:02:03.472679
2223	11-10010233	HOSPITAL ORANG ASLI GOMBAK	hospital	SELANGOR	GOMBAK	KM 24 JALAN PAHANG LAMA, 53100		3.2921	101.73121	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.599651	2026-11-18 04:02:03.472681
2224	11-10020015	HOSPITAL TENGKU PERMAISURI NORASHIKIN (HOSPITAL KAJANG)	hospital	SELANGOR	HULU LANGAT	JALAN SEMENYIH, 43000		2.993393	101.792729	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.600961	2026-11-18 04:02:03.472683
2225	11-10020022	HOSPITAL AMPANG	hospital	SELANGOR	HULU LANGAT	JALAN MEWAH UTARA, 68000		3.128273	101.763378	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.602268	2026-11-18 04:02:03.472685
2226	11-10030016	HOSPITAL KUALA KUBU BHARU	hospital	SELANGOR	HULU SELANGOR	JALAN HOSPITAL, 44000		3.564983	101.652827	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.603671	2026-11-18 04:02:03.472687
2227	11-10040013	HOSPITAL TENGKU AMPUAN RAHIMAH	hospital	SELANGOR	KLANG	JALAN LANGAT, 41200 KLANG, SELANGOR, 41200		3.020082	101.439859	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.6049	2026-11-18 04:02:03.47269
2228	11-10050014	HOSPITAL BANTING	hospital	SELANGOR	KUALA LANGAT	JALAN SULTAN ALAM SHAH, 42700		2.803472	101.49389	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.606066	2026-11-18 04:02:03.472692
2229	11-10060020	HOSPITAL TANJONG KARANG	hospital	SELANGOR	KUALA SELANGOR	TANJUNG KARANG, 45500		3.424991	101.179107	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.607403	2026-11-18 04:02:03.472694
2230	11-10070294	HOSPITAL SHAH ALAM	hospital	SELANGOR	PETALING	PERSIARAN KAYANGAN, SEKSYEN 7, 40000		3.071447	101.490757	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.60872	2026-11-18 04:02:03.472696
2231	11-10080021	HOSPITAL TENGKU AMPUAN JEMAAH, SABAK BERNAM	hospital	SELANGOR	SABAK BERNAM	45200 SABAK BERNAM, 45200		3.759921	100.989075	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.609963	2026-11-18 04:02:03.472698
2232	11-10090018	HOSPITAL SULTAN IDRIS SHAH	hospital	SELANGOR	SEPANG	JALAN PUCHONG, 43000		2.976263	101.720189	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.611069	2026-11-18 04:02:03.4727
2233	11-10072300	HOSPITAL CYBERJAYA	hospital	SELANGOR	SEPANG	PERSIARAN SEPANG, CYBER 11, 63000 CYBERJAYA, SELANGOR, 63000		2.920836	101.631289	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.612318	2026-11-18 04:02:03.472702
2234	12-10070778	HOSPITAL SULTAN ABDUL AZIZ SHAH (HSAAS)	hospital	SELANGOR	SEPANG	HOSPITAL SULTAN ABDUL AZIZ SHAH (HSAAS), PERSIARAN MARDI - UPM, 43400 SERDANG, SELANGOR, 43400		2.980129987	101.7178522	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.613621	2026-11-18 04:02:03.472704
2235	12-10010762	PUSAT PAKAR PERUBATAN UITM (SUNGAI BULOH)	hospital	SELANGOR	GOMBAK	PUSAT PAKAR PERUBATAN UITM (SUNGAI BULOH), KAMPUS SUNGAI BULOH, JALAN HOSPITAL, 47000 SUNGAI BULOH, SELANGOR, 47000		3.220603677	101.5933587	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.614933	2026-11-18 04:02:03.472706
2236	12-10042306	HOSPITAL AL- SULTAN ABDULLAH, UITM	hospital	SELANGOR	KUALA SELANGOR	HOSPITAL AL-SULTAN ABDULLAH, UNIVERSITI TEKNOLOGI MARA, 42300 BANDAR PUNCAK ALAM, SELANGOR, 42300		3.210441463	101.4513777	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.616098	2026-11-18 04:02:03.472708
2237	11-11010010	HOSPITAL BESUT	hospital	TERENGGANU	BESUT	JALAN PASIR AKAR, JERTEH, 22000		5.729077	102.493452	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.617353	2026-11-18 04:02:03.47271
2238	11-11020011	HOSPITAL DUNGUN	hospital	TERENGGANU	DUNGUN	HOSPITAL DUNGUN, 23000		4.752088	103.414453	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.618502	2026-11-18 04:02:03.472712
2239	11-11030012	HOSPITAL HULU TERENGGANU	hospital	TERENGGANU	HULU TERENGGANU	BTU 23, JALAN KUALA BERANG, 21700		5.073457	103.044823	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.619852	2026-11-18 04:02:03.472714
2240	11-11040013	HOSPITAL KEMAMAN	hospital	TERENGGANU	KEMAMAN	JALAN DA' OMAR, CUKAI, 24000		4.232059	103.420885	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.621139	2026-11-18 04:02:03.472716
2241	11-11050009	HOSPITAL SULTANAH NUR ZAHIRAH, KUALA TERENGGANU	hospital	TERENGGANU	KUALA TERENGGANU	JALAN SULTAN MAHMUD, 20400		5.324317	103.151292	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.622505	2026-11-18 04:02:03.472719
2242	11-11070014	HOSPITAL SETIU	hospital	TERENGGANU	SETIU	BANDAR PERMAISURI, 22100		5.514307	102.770142	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.623827	2026-11-18 04:02:03.472721
2243	12-11080321	HOSPITAL PENGAJAR UNIVERSITI SULTAN ZAINAL ABIDIN	hospital	TERENGGANU	KUALA NERUS	HOSPITAL PENGAJAR UNIVERSITI SULTAN ZAINAL ABIDIN, 21300 KUALA NERUS, TERENGGANU, 21300		5.402479768	103.084142	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.624966	2026-11-18 04:02:03.472723
2244	11-14010002	HOSPITAL KUALA LUMPUR	hospital	WILAYAH PERSEKUTUAN KUALA LUMPUR	KUALA LUMPUR	JALAN PAHANG, 50586		3.171983	101.699818	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.626145	2026-11-18 04:02:03.472725
2245	11-15010003	HOSPITAL LABUAN	hospital	WILAYAH PERSEKUTUAN LABUAN	LABUAN	PETI SURAT 81006, 87020		5.31062	115.23066	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.627385	2026-11-18 04:02:03.472727
2246	11-16010002	HOSPITAL PUTRAJAYA	hospital	WILAYAH PERSEKUTUAN PUTRAJAYA	PUTRAJAYA	PUSAT PENTADBIRAN KERAJAAN PERSEKUTUAN, PRESINT 7, 62250		2.929623	101.673299	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.628542	2026-11-18 04:02:03.472729
2247	11-01020020	HOSPITAL PERMAI	hospital	JOHOR	JOHOR BAHRU	JALAN TAMPOI, TAMPOI, 81200		1.5209	103.71261	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.629851	2026-11-18 04:02:03.472731
2248	11-08050025	HOSPITAL BAHAGIA ULU KINTA	hospital	PERAK	KINTA	TANJONG RAMBUTAN, 31250		4.674394	101.1509324	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.63099	2026-11-18 04:02:03.472733
2249	12-12060416	HOSPITAL ANGKATAN TENTERA WILAYAH KOTA KINABALU	hospital	SABAH	KOTA KINABALU	HOSPITAL ANGKATAN TENTERA WILAYAH KOTA KINABALU PANGKALAN TLDM, TELUK SEPANGGAR, 88846, KOTA KINABALU, SABAH, 89200		6.087874185	116.100554	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.632176	2026-11-18 04:02:03.472735
2250	11-12060045	HOSPITAL WANITA DAN KANAK - KANAK SABAH	hospital	SABAH	KOTA KINABALU	KARUNG BERKUNCI 187, 88996		6.01396	116.11912	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.633515	2026-11-18 04:02:03.472737
2251	11-12060046	HOSPITAL MESRA BUKIT PADANG	hospital	SABAH	KOTA KINABALU	PETI SURAT 11342, BUKIT PADANG, 88815		5.95019	116.10534	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.634678	2026-11-18 04:02:03.472739
2252	11-13220638	PUSAT JANTUNG SARAWAK	hospital	SARAWAK	SAMARAHAN	JALAN EXPRESSWAY, 94300		1.480792	110.419612	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.635852	2026-11-18 04:02:03.472741
2253	11-13110038	HOSPITAL SENTOSA	hospital	SARAWAK	KUCHING	KOTA SENTOSA, BATU 7, JALAN PENRISSEN, 93250		1.463741	110.328892	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.637097	2026-11-18 04:02:03.472743
2254	11-10010023	PUSAT KAWALAN KUSTA NEGARA	hospital	SELANGOR	GOMBAK	SUNGAI BULUH, 47000		3.22215	101.58389	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.638535	2026-11-18 04:02:03.472745
2255	11-14010007	INSTITUT PERUBATAN RESPIRATORI	hospital	WILAYAH PERSEKUTUAN KUALA LUMPUR	KUALA LUMPUR	JALAN PAHANG, 53000		3.17563	101.69965	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.639668	2026-11-18 04:02:03.472748
2256	11-14010056	HOSPITAL REHABILITASI CHERAS	hospital	WILAYAH PERSEKUTUAN KUALA LUMPUR	KUALA LUMPUR	JALAN YAACOB LATIF, BANDAR TUN RAZAK, 56000		3.105699	101.728206	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.640877	2026-11-18 04:02:03.47275
2257	11-14010410	HOSPITAL TUNKU AZIZAH	hospital	WILAYAH PERSEKUTUAN KUALA LUMPUR	KUALA LUMPUR	JALAN RAJA MUDA ABDUL AZIZ KAMPUNG BARU, 50300		3.169908	101.702768	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.642056	2026-11-18 04:02:03.472752
2258	12-14010030	HOSPITAL CANSELOR TUANKU MUHRIZ UKM	hospital	WILAYAH PERSEKUTUAN KUALA LUMPUR	KUALA LUMPUR	HOSPITAL UNIVERSITI KEBANGSAAN MALAYSIA, JALAN YAACOB LATIF KUALA LUMPUR, BANDAR TUN RAZAK, 56000 CHERAS, WILAYAH PERSEKUTUAN KUALA LUMPUR, 56000		3.098015403	101.7245244	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.643417	2026-11-18 04:02:03.472754
2259	12-14010031	PUSAT PERUBATAN UNIVERSITI MALAYA	hospital	WILAYAH PERSEKUTUAN KUALA LUMPUR	KUALA LUMPUR	JLN PROFESOR DIRAJA UNGKU AZIZ, LEMBAH PANTAI, 59100 KUALA LUMPUR, SELANGOR, 59100		3.113746817	101.6528158	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.644659	2026-11-18 04:02:03.472756
2260	12-14011188	HOSPITAL PAKAR KANAK KANAK UKM	hospital	WILAYAH PERSEKUTUAN KUALA LUMPUR	KUALA LUMPUR	HOSPITAL PAKAR KANAK KANAK UNIVERSITI KEBANGSAAN MALAYSIA, JALAN YAACOB LATIF KUALA LUMPUR, BANDAR TUN RAZAK, 56000 CHERAS, WILAYAH PERSEKUTUAN KUALA LUMPUR, 56000		3.101317137	101.7259704	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.646035	2026-11-18 04:02:03.472758
2261	12-14010055	HOSPITAL ANGKATAN TENTERA TUANKU MIZAN	hospital	WILAYAH PERSEKUTUAN KUALA LUMPUR	KUALA LUMPUR	3, JALAN 4/27A, SEKSYEN 2 WANGSA MAJU, 53300 KUALA LUMPUR, WILAYAH PERSEKUTUAN KUALA LUMPUR, 53300		3.209828157	101.73822	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.647204	2026-11-18 04:02:03.47276
2262	11-16010075	INSTITUT KANSER NEGARA	hospital	WILAYAH PERSEKUTUAN PUTRAJAYA	PUTRAJAYA	NO. 4, JALAN P7, PRESINT 7, 62250		2.927047	101.673623	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.648536	2026-11-18 04:02:03.472762
2263	12-12070783	HOSPITAL PENGAJAR UNIVERSITI MALAYSIA SABAH	hospital	SABAH	KOTA KINABALU	HOSPITAL UNIVERSITI MALAYSIA SABAH, JALAN UMS, 88400 KOTA KINABALU, SABAH, MALAYSIA., 88400		6.048808951	116.1297614	Active	MOH Malaysia	https://raw.githubusercontent.com/MoH-Malaysia/data-resources-public/main/facilities_master.csv	2026-11-18 04:01:59.649826	2026-11-18 04:02:03.472764
\.


--
-- Data for Name: inventory_items; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.inventory_items (id, item, available, in_use, reserved, icon, created_at) FROM stdin;
1	Food Packs	800	200	150	package	2026-10-13 06:29:28.296445
2	Boats	15	5	3	boat	2026-10-13 06:29:28.29646
3	Blankets	350	100	50	blanket	2026-10-13 06:29:28.296464
4	Medical Kits	150	40	10	kit	2026-10-13 06:29:28.296467
5	Water Bottles	1200	300	200	water	2026-10-13 06:29:28.296469
\.


--
-- Data for Name: mission_applications; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.mission_applications (id, mission_id, volunteer_id, status, applied_at) FROM stdin;
2	3	8	Approved	2026-10-25 15:21:05.221859
1	1	8	Approved	2026-10-12 15:03:46.604308
3	2	8	Rejected	2026-10-25 15:22:09.342715
4	3	11	Approved	2026-10-25 16:20:59.951203
5	1	11	Rejected	2026-10-25 16:21:04.008334
6	2	11	Rejected	2026-10-26 15:38:57.088248
7	3	12	Applied	2026-10-28 07:35:40.58792
8	2	12	Approved	2026-10-28 07:35:52.556491
\.


--
-- Data for Name: missions; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.missions (id, title, location, task, mission_date, capacity, organization, status, created_by, created_at, latitude, longitude) FROM stdin;
4	kkk	kota tinggi, johor	pppppppp	2026-11-05	10	the hope branch	Available	10	2026-10-28 14:14:12.767337	1.7329	103.9014
5	AAA	Ipoh, Perak	OOQOQ	2026-12-17	10	The hope Branch	Available	10	2026-10-28 14:26:16.3361	4.5986817	101.0900236
2	FreshStart	Gua Musang, Kelantan	Campaigns or Fundraising	2026-12-04	30	NGO Malaysia	Available	5	2026-10-12 15:29:14.848785	5.0198136	102.0382663
1	Flood Relief Distribution	Kampung Melayu, Johor	Food Distribution	2026-12-31	20	NGO Malaysia	Available	5	2026-10-12 15:03:11.224859	2.2060803	102.8106866
3	Flood Relife	Skudai, Johor	jsjja	2026-12-17	25	The hope branch	Available	10	2026-10-25 15:19:54.0787	1.5369721	103.662103
\.


--
-- Data for Name: notifications; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.notifications (id, kind, title, location, description, unread, created_at, user_id) FROM stdin;
1	alert	High Flood Alert	Kuala Lumpur	Heavy rainfall expected in Kuala Lumpur area. Please prepare evacuation and safety measures.	t	2026-10-06 07:42:09.899795	\N
3	resource	Resource Request Approved	NGO Malaysia Warehouse	Your request for Food Packs has been approved and is ready for dispatch.	f	2026-10-06 07:42:09.89981	\N
4	report	New Emergency Report	Kuala Krai, Kelantan	Flood water is rising near residential area	f	2026-10-06 13:38:23.486146	\N
2	report	New Emergency Report	Shah Alam, Selangor	A new flash flood report was submitted from Shah Alam, Selangor.	f	2026-10-06 07:42:09.899805	\N
5	report	New Emergency Report	Tapah,Perak	oooo	f	2026-10-06 14:49:48.707758	\N
6	application	Mission Application Approved	Skudai, Johor	Your application for 'Flood Relife' has been approved by the NGO Coordinator.	f	2026-10-25 16:21:40.193529	11
8	application	Mission Application Rejected	Gua Musang, Kelantan	Your application for 'FreshStart' has been rejected by the NGO Coordinator.	f	2026-10-26 15:39:45.29435	11
7	application	Mission Application Rejected	Kampung Melayu, Johor	Your application for 'Flood Relief Distribution' has been rejected by the NGO Coordinator.	f	2026-10-26 15:39:32.270865	11
9	application	Mission Application Approved	Gua Musang, Kelantan	Your application for 'FreshStart' has been approved by the NGO Coordinator.	f	2026-11-02 15:35:16.196538	12
\.


--
-- Data for Name: reports_emergency; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.reports_emergency (id, full_name, phone, location, disaster_type, description, photo_path, video_path, latitude, longitude, status, created_at) FROM stdin;
1	Siti Aminah	+60 13-222 1188	Shah Alam, Selangor	Flash Flood	Water rising near residential area. Families need evacuation support.	\N	\N	3.0733	101.5185	New	2026-10-06 07:42:09.916207
2	Ali	0123456789	Kuala Krai, Kelantan	Flood	Flood water is rising near residential area	\N	\N	5.5308	102.2013	New	2026-10-06 13:38:23.462104
3	Ikhmal Iman	0193973527	Tapah,Perak	Flood	oooo	photo_1f26653ace2ccf20.jpg	video_c2b36de72f9d2f7f.mp4	4.198	101.259	New	2026-10-06 14:49:48.458219
4	Liyana Hazirah	01738392736	Ipoh, Perak	Flash Flood	qqq	photo_58ab02ffd2f6cf45.png	video_469911597b10bdd9.mp4	4.5975	101.0901	New	2026-10-07 14:30:06.575554
5	Nazmi	01472837362	Kulai, Johor	Flood	ajwm	photo_98861a654c85514e.jpg	video_13729bc5cc9ee26c.mp4	1.6561	103.6032	New	2026-10-07 14:33:34.75788
6	Syahmi	014572829	Pontian, Johor	Flood	aaaaaa	photo_feebdcd63596cf2d.jpg	video_52111b65510b8c03.mp4	1.4854	103.389	New	2026-10-07 14:38:59.49195
7	Areef Imran	0178392627	Sungai petani, kedah	Flash Flood	bdnsns	photo_2ea74f12eebdc105.jpg	\N	5.6435195	100.4869513	New	2026-10-08 14:21:08.983162
\.


--
-- Data for Name: resource_requests; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.resource_requests (id, item, quantity, notes, created_at) FROM stdin;
1	Boats	10	Flash Flood in Kampung Melayu	2026-10-13 07:18:56.167785
2	Water Bottles	10	ww	2026-10-13 07:34:23.928717
\.


--
-- Data for Name: users; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.users (id, email, password_hash, role, full_name, phone, organization, role_label, created_at, address) FROM stdin;
1	test@resq.com	scrypt:32768:8:1$64WPruvTeNgvD8UL$60e0dcfc0a6e2c2635ac793440166ed3bb9882c3507195e66e9a1e29153b824e0835f31150c93ddc23f894c4a9e3e623e5ebf378ae94abb8acad829f0e339c22	volunteer			RESQ Volunteer Network	Public Volunteer	2026-10-06 10:28:24.981516	
2	ngo@resq.com	scrypt:32768:8:1$vwgFnFUuyhhcyP7f$c33b4cdd4fd1b4095d4a1225266958b9d9b6a15d1a1e23a04697ee8acb8b9ba4ac9201f53b45622dddfe32f31b99e05d6857c983f33a74ab8264212350dafe49	ngo			NGO Malaysia	NGO Coordinator	2026-10-06 13:22:10.142377	
3	Admin@resq.com	scrypt:32768:8:1$PAyNfPQ2teoucNPF$a114508be730818cb051738358c29cd89f38b01f0483a8a60c3e02ee20d17a1f9f812119e5aba726ad88db6077bd4b90e5ed525595af629a47dd3337fbc83624	ngo			NGO Malaysia	NGO Coordinator	2026-10-06 15:11:40.1971	
4	admin@ngo.com	scrypt:32768:8:1$FbKplXvTpqD8oAhr$e7a5a038431ef389fb1277053395365dd42779520e82c37b023e33b72136e5bbbc30d4a7b4940af38117440bf8db41e75e8c63d3256afb12f6a06462f5531d28	ngo			NGO Malaysia	NGO Coordinator	2026-10-06 15:27:16.019558	
6	abu@gmail.com	scrypt:32768:8:1$G7jDhsmptSJ6eOUX$1ef7bf5730d555336101befb17d58985fc5aa622cb729702db742a36e72638bd8e552565b311cd3095e80635db919b46fa3794516bd20741ca33d050d9b87366	volunteer	Abu bin Ali	01672864537	RESQ Volunteer Network	Public Volunteer	2026-10-07 22:06:10.277824	
7	abu@resq.com	scrypt:32768:8:1$TteC4vdbb1vqKVOw$a40e0e59a8d50cfe4b017d55d78769d4e0a0069e4812de8e8383daf9fc758c49ca6548c4ed953ccf75c486b5f26eb3e1bcb843388e9d8db257a81d8c84701227	volunteer			RESQ Volunteer Network	Public Volunteer	2026-10-07 14:06:26.681644	
8	aneesa12@gmail.com	scrypt:32768:8:1$VMf5e3uFKRKShc5R$b53f580cd446c368d546b0610c3892b276864190f383693335343dea86dea17b730d76858d1903fd200624c9be89dc20266c3508a5d7be2c01ac507af90ca64b	volunteer	aneesa	01927921772	RESQ Volunteer Network	Public Volunteer	2026-10-12 22:44:51.862893	
5	admin@resq.com	scrypt:32768:8:1$Tg211fWPaieCBg9L$0042c347d09e56d23485389bd50769a965c6911d51a455963632dba2f87c50f6daa0a118588b49aea50686a78040baa9a52734f7e56925dfb396d4e55068e6f7	ngo	Ahmad Iman bin Imran	018292929	Resq Malaysia	NGO Coordinator	2026-10-07 13:30:12.057368	
9	dahlia@gmail.com	scrypt:32768:8:1$NMoZE0dhC9BZZIym$18d7d58be03ca30e33d7086b7265ecf497da6e83749a85b1a18f47ed1977931965bc183a4ba42e697d73ac2e8387dcd70bfd149936c42f473217ea5137dfd9a9	volunteer	Dahlia Rizal	016839272	RESQ Volunteer Network	Public Volunteer	2026-10-13 21:39:38.465038	
11	imran@gmail.com	scrypt:32768:8:1$1INR8XE5gM3EeGWJ$a40930eb5dc395b3b335b6aaa9693e83c2046442c4c23b184872c57b7a448be0e275c4a4abe0a17cf233ee561bd55137570bf00d57f4ca3c768b64ceb59de645	volunteer	Imran Aufa	0182982992	RESQ Volunteer Network	Public Volunteer	2026-10-26 00:20:50.444888	
12	aini@gmail.com	scrypt:32768:8:1$ATwCGxLF5M26PyQk$02a47fe2dc128dcef1f23628731b3d2c31e0757313d4429ac9492788d84446c261b1946c221d662a87233edb51c84ee26419968742322aefeab1dd56bd8dd91a	volunteer	Aini Syahirah	01782927282	-	Public Volunteer	2026-10-28 15:33:09.937627	Kota Tinggi, Johor
10	nazmi@gmail.com	scrypt:32768:8:1$5qQT4pAF0aBq4wmT$34b939aaae6a6f009e6664ce05425c6208c647faf5ed3c614d8fd0becbc6f914dc6c18bfa48177e10891846ebc1fe96ec0e4b0a735b5d1c36ea3d2a1aeb7da95	ngo	Zulnazmi bin Kamalrudin	01937392726	The hope branch	NGO Coordinator	2026-10-25 23:18:41.59824	No 15, Kmapung Batu 30, Pengkalan Raja, 81500, Pekan Nenas, Johor
\.


--
-- Name: facilities_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.facilities_id_seq', 5178, true);


--
-- Name: inventory_items_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.inventory_items_id_seq', 6, true);


--
-- Name: mission_applications_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.mission_applications_id_seq', 8, true);


--
-- Name: missions_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.missions_id_seq', 5, true);


--
-- Name: notifications_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.notifications_id_seq', 9, true);


--
-- Name: reports_emergency_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.reports_emergency_id_seq', 7, true);


--
-- Name: resource_requests_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.resource_requests_id_seq', 2, true);


--
-- Name: users_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.users_id_seq', 12, true);


--
-- Name: facilities facilities_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.facilities
    ADD CONSTRAINT facilities_pkey PRIMARY KEY (id);


--
-- Name: inventory_items inventory_items_item_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.inventory_items
    ADD CONSTRAINT inventory_items_item_key UNIQUE (item);


--
-- Name: inventory_items inventory_items_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.inventory_items
    ADD CONSTRAINT inventory_items_pkey PRIMARY KEY (id);


--
-- Name: mission_applications mission_applications_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.mission_applications
    ADD CONSTRAINT mission_applications_pkey PRIMARY KEY (id);


--
-- Name: missions missions_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.missions
    ADD CONSTRAINT missions_pkey PRIMARY KEY (id);


--
-- Name: notifications notifications_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.notifications
    ADD CONSTRAINT notifications_pkey PRIMARY KEY (id);


--
-- Name: reports_emergency reports_emergency_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.reports_emergency
    ADD CONSTRAINT reports_emergency_pkey PRIMARY KEY (id);


--
-- Name: resource_requests resource_requests_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.resource_requests
    ADD CONSTRAINT resource_requests_pkey PRIMARY KEY (id);


--
-- Name: users users_email_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_email_key UNIQUE (email);


--
-- Name: users users_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_pkey PRIMARY KEY (id);


--
-- Name: ix_facilities_facility_type; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_facilities_facility_type ON public.facilities USING btree (facility_type);


--
-- Name: ix_mission_applications_mission_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_mission_applications_mission_id ON public.mission_applications USING btree (mission_id);


--
-- Name: ix_mission_applications_volunteer_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_mission_applications_volunteer_id ON public.mission_applications USING btree (volunteer_id);


--
-- Name: ix_notifications_user_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_notifications_user_id ON public.notifications USING btree (user_id);


--
-- Name: notifications notifications_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.notifications
    ADD CONSTRAINT notifications_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.users(id);


--
-- PostgreSQL database dump complete
--

\unrestrict Zbhh2mIapQDu7efx4l5KI8eAbciwaBaqpwv82LbtAM9U3wXWcWmYMbWvSlnlkOr

