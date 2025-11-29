from enum import Enum
import sys

class CaseStatus(enum.Enum):
    CLOSED = "Closed"
    OPEN = "Open"

class CaseClosureType(enum.Enum):
    POST_TPR = "Post Termination of Parental Rights"
    PG = "Permanent Guardianship"
    REUNI = "Post Six Month Reunification with a Parent"
    ADOPT = "Post Adoption"
    APPLA = "Another Approved Permanent Arrangment"
    AGED = "Child Aged Out of Juvenile Jurisdiction"

class DispoStatus(enum.Enum):
    PRE_DISPO = "Pre-disposition"
    POST_DISPO = "Post-disposition"

class CaseYear(enum.Enum):
    FIRST = "First"
    SECOND = "Second"
    THIRD = "Third"
    LATER = "Case is four years or older"

class Client():
    __init__(self, first_name, last_name, client_type, phone_number, date_of_birth, related_cases=False):
        self.first_name = first_name
        self.last_name = last_name
        self.client_type = client_type
        self.phone_number = phone_number
        self.date_of_birth = date_of_birth

        self.age = sys.todaysdate - self.date_of_birth

        self.related_cases = related_cases
        if self.related_cases:
            self.related_case_number = "42-2025-DP-000000"

class ClientType(enum.Enum):
    MOTHER = "Mother"
    FATHER = "Father"
    CHILD = "Child"

class ChildType(enum.Enum):
    AUT = "Autism"
    SP_TREAT = "Specialized Treatment Home"
    RF_MED = "Child Refuses Psychotropic Medication"
    OTHR_LRN = "Other Learning Disability"

class HearingType(enum.Enum):
    SHELTER = "Shelter Hearing"
    CHP_39_INJ = "Chapter 39 Injunction Hearing"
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


class HearingTypeTag(enum.Enum):
    INITIAL = "Initial"
    CONTINUED = "Continued"
    REVIEW = "Review"
    SECOND = "Second"
    THIRD = "Third"
    PERM = "Permanency"

class PleaType(enum.Enum):
    DENIAL = "Denial of the Petition's Allegations"
    CONSENT = "Consent to the Petion on Limited Grounds"
    ADMIT = "Admission of the Petition's Allegations"

class FilingType(enum.Enum):
    NOA = "Notice of Appearance"
