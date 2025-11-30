from enum import Enum
import sys, re

class Case():
    def __init__(self, case_number, case_name):
        self.case_number = case_number
        self.case_year = re.match(r"-\d{4}-", case_number).group(0)[1:-1]
        self.case_county = re.match(r"^\d{2}", case_number).group(0)
        self.case_name = case_name
        self.case_children = []
        self.parties = []

class Appeal(Case):
    def __init__(self, case_number, case_name, app_case_number):
        super().__init__(case_number, case_name)
        self.app_case_number = app_case_number

class CaseType(Enum):
    DEP = "Dependency"
    TPR = "Termination of Parental Rights"
    INJ = "Chapter 39 Injunction"

class CaseTypeTag(Enum):
    RE_OPEN = "Re-opened for Judicial Jurisdiction"

class CaseJACStatus(Enum):
    OPEN = "Open"
    NOT_OPEN = "Not Opened"

class JACBillingStatus(Enum):
    NOT_BILLED = "No billings entered"
    BILLED_FIRST = "Billed for first year"
    BILLED_SEC = "Billed for second year"
    BILLED_THRD = "Billed for third year"

class JACBillingType(Enum):
    FIRST_FF = "First year - full fee"
    SUB_APT = "First year - subsequent appointment"
    SEC_YR = "Second Year"
    SUB_YR = "Subsequent year after date of appointment"

class CaseStatus(Enum):
    CLOSED = "Closed"
    OPEN = "Open"

class CaseClosureType(Enum):
    TPR = "Post Termination of Parental Rights"
    PG = "Permanent Guardianship"
    REUNI = "Post Six Month Reunification with a Parent"
    ADOPT = "Post Adoption"
    APPLA = "Another Approved Permanency Arrangment"
    AGED = "Child Aged Out of Juvenile Jurisdiction"

class DispoStatus(Enum):
    PRE_DISPO = "Pre-disposition"
    POST_DISPO = "Post-disposition"

class CaseYear(Enum):
    FIRST = "First"
    SECOND = "Second"
    THIRD = "Third"
    LATER = "Case is four years or older"

class Person():
    def __init__(self, first_name, last_name, email_address, phone_number, case_number):
        self.first_name = first_name
        self.last_name = last_name
        self.email_address = email_address
        self.phone_number = phone_number

    def info():
        return f"{last_name}, {first_name} [{email_address}] ({phone_number})"

class IncarceratedClient(Client):
    def __init__(self, first_name, last_name, email_address, phone_number, case_number, class_ofc, facility_name):
        super().__init(first_name, last_name, email_address, phone_number, case_number, client_type, companion_cases=False)
        self.classification_officer = class_ofc
        self.facility_name = facility_name

    def more_info():
        return self.info() + f" |{classification_officer}| {facility_name}"

class Parent(Person):
    def __init__(self, first_name, last_name, email_address, phone_number):
        super().__init__(first_name, last_name, email_address, phone_number, date_of_birth)
        self.children = []

class Physician(Person):
    def __init__(self, first_name, last_name, email_address, phone_number, patient, assessment=None):
        super().__init__(first_name, last_name, email_address, phone_number, date_of_birth)
        self.patient = patient
        self.assessment = assessment

class GALO_Attorney(Attorney):
    def __init__(self, first_name, last_name, email_address, phone_number, client, galo_cam, galo_vol):
        super().__init__(first_name, last_name, email_address, phone_number, date_of_birth)
        self.galo_cam = galo_cam
        self.gale_vol = galo_vol

class CLS_Attorney(Attorney):
    def __init__(self, first_name, last_name, email_address, phone_number, client, fcm, fcms):
        super().__init__(first_name, last_name, email_address, phone_number, date_of_birth)
        self.fcm = fcm
        self.fcms = fcms

class GALO_Child_Advocate_Manager(Person):
    def __init__(self, first_name, last_name, email_address, phone_number, galo_vol, galo_attny):
        super().__init__(first_name, last_name, email_address, phone_number, date_of_birth)
        self.galo_vol = galo_vol
        self.galo_attny = galo_attny

class GAL_Volunteer(Person):
    def __init__(self, first_name, last_name, email_address, phone_number, galo_cam, galo_attny):
        super().__init__(first_name, last_name, email_address, phone_number, date_of_birth)
        self.galo_cam = galo_cam
        self.galo_attny = galo_attny

class Caregiver(Person):
    def __init__(self, first_name, last_name, email_address, phone_number, children):
        super().__init__(first_name, last_name, email_address, phone_number, date_of_birth)
        self.children = children

class Case_Manager(Person):
    def __init__(self, first_name, last_name, email_address, phone_number, case_number):
        super().__init__(first_name, last_name, email_address, phone_number, date_of_birth)
        self.case_number = case_number

class Witness(Person):
    def __init__(self, first_name, last_name, email_address, phone_number, case_number):
        super().__init__(first_name, last_name, email_address, phone_number, date_of_birth)
        self.case_number = case_number

class Case_Manager_Supervisor(Case_Manager):
    def __init__(self, first_name, last_name, email_address, phone_number, case_number, case_manager):
        super().__init__(first_name, last_name, email_address, phone_number, date_of_birth, case_number)
    self.case_manager = case_manager

class Judicial_Officer(Person):
    def __init__(self, first_name, last_name, email_address, phone_number, judicial_assistant):
        super().__init__(first_name, last_name, email_address, phone_number, date_of_birth)

class Judge(Judicial_Officer):
    def __init__(self, first_name, last_name, email_address, phone_number, judicial_assistant):
        super().__init__(first_name, last_name, email_address, phone_number, date_of_birth)
        self.finalAuthority = True

class Magistrate(Judicial_Officer):
    def __init__(self, first_name, last_name, email_address, phone_number, judicial_assistant):
        super().__init__(first_name, last_name, email_address, phone_number, date_of_birth)
        self.requiresAssignment = True

class Attorney(Person)
    def __init__(self, first_name, last_name, email_address, phone_number, client):
        super().__init__(first_name, last_name, email_address, phone_number, date_of_birth)
        self.client = client

class Client(Person):
    def __init__(self, first_name, last_name, email_address, phone_number, date_of_birth, case_number, client_type, attorney, companion_cases=False):
        super().__init__(first_name, last_name, email_address, phone_number, date_of_birth, case_number)
        self.client_type = client_type
        self.companion_cases = companion_cases
        self.attorney = attorney

class PartyType(Enum):
    CLS = "Children's Legal Services"
    GALO = "Guardian ad Litem Program"
    MOTHER = "Mother"
    FATHER = "Father"
    CHILD = "Child's Attorney ad Litem"
    OTHER = "Other Interested Party (Judicially Recognized)"

class ClientType(Enum):
    MOTHER = "Mother"
    FATHER = "Father"
    CHILD = "Child"

class ChildClientType(Enum):
    AUT = "Autism"
    SP_TREAT = "Specialized Treatment Home"
    RF_MED = "Child Refuses Psychotropic Medication"
    OTHR_LRN = "Other Learning Disability"

class HearingType(Enum):
    SHELTER = "Shelter Hearing"
    INJ = "Chapter 39 Injunction Hearing"
    TPR_ADV = "Termination of Parental Rights Advisory Hearing"
    TPR_ADJ = "Termination of Parental Rights Adjudicatory Hearing"
    DEP_ARRGN = "Dependency Arraignment"
    DEP_PTC = "Dependency Pre-Trial Conference"
    DEP_ADJ = "Dependency Adjudicatory Hearing"
    TPR_PTC = "Termination of Parental Rights Pre-Trial Conference"
    JR = "Judicial Review"
    MED_MOT = "Motion for Medical Treatment"
    MOT_OTHER = "Motion for Other Judicial Action (Unspecified)"
    CHNGE_PLC = "Motion for Change of Placement"
    MOT_WTHDRW = "Motion to Withdraw as Counsel of Record"
    MOD_VISIT = "Motion to Modify Visitation Rights"
    REUNIF = "Motion to Reunify Child(ren) with Parent(s)"

class HearingTypeTag(Enum):
    INITIAL = "Initial"
    CONTINUED = "Continued"
    REVIEW = "Review"
    SECOND = "Second"
    THIRD = "Third"
    PERM = "Permanency"

class PleaType(Enum):
    DENIAL = "Denial of the Petition's Allegations"
    CONSENT = "Consent to the Petion on Limited Grounds"
    ADMIT = "Admission of the Petition's Allegations"

class FilingType(Enum):
    NOA = "Notice of Appearance"
    NOF = "Notice of Filing"
    COA = "Change of Address"
    PTS = "Pre-Trial Statement"
    MOT = "Motion for Judicial Action"

class MotionType(Enum)
    APPEAR = "Motion to Appear Remotely"
    TRANS = "Motion to Transport"
    WTHDRW = "Motion to Withdraw as Counsel of Record"
    EXPND = "Motion to Expand to Unsupervised Visitation"
    REUNI = "Motion to Reunify Child(ren) with Parent(s)"

class Pleading():
    def __init__(self, pdf_image, filer, date_of_filing):
        self.pdf_image = pdf_image
        self.filer = filer
        self.date_of_filing = date_of_filing

class Motion(Pleading):
    def __init__(self, pdf_image, filer, date_of_filing, motion_type):
        super().__init__(pdf_image, filer, date_of_filing)
        self.motion_type = motion_type

class Order(Pleading):
    def __init__(self, pdf_image, filer, date_of_filing, date_of_effect):
        super().__init__(pdf_image, filer, date_of_filing)
        self.date_of_effect = date_of_effect

class ProposedOrder(Order):
    def __init__(self, pdf_image, filer, date_of_filing, consents):
        super().__init__(pdf_image, filer, date_of_filing)
        self.consents = consents
