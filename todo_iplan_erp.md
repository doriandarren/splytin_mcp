
# Base de datos IPLAN ERP


[accordances] Accordance *** Accordances : cycle_id:bigint(20) unsigned bill_vendor:varchar(120) vendor_invoice_date:date description:varchar(500) accepted:date
type:varchar(120) amount:decimal(8,2) employee_id:bigint(20) unsigned notes:text payment_in_advance:tinyint(1) service_execution:date 
description_execution:varchar(2000) provision:tinyint(1) payment_day:tinyint(1) payment_day_value:varchar(120) reason_payment_day:text urgent:tinyint(1) 
urgent_date:date urgent_justification:text

[accordances_bills] AccordancesBill *** AccordancesBills : bill_id:bigint(20) unsigned accordance_id:bigint(20) unsigned percentage:decimal(8,2)

[accordances_cost_not_invoices] AccordancesCostNotInvoice *** AccordancesCostNotInvoices : cost_id:bigint(20) unsigned accordance_id:bigint(20) unsigned 
percentage:decimal(8,2)

[accordances_tickets] AccordancesTicket *** AccordancesTickets : ticket_id:bigint(20) unsigned accordance_id:bigint(20) unsigned percentage:decimal(8,2)

[agreement_department] AgreementDepartment *** AgreementDepartments : department_id:bigint(20) unsigned agreement_id:bigint(20) unsigned

[agreement_production_unit] AgreementProductionUnit *** AgreementProductionUnits : agreement_id:bigint(20) unsigned production_unit_id:bigint(20) unsigned

[agreement_project_summaries] AgreementProjectSummary *** AgreementProjectSummaries : agreement_project_summaries_id:bigint(20) unsigned 
agreement_project_summaries_type:varchar(120) certification:decimal(15,2) certification_pending:decimal(15,2) production:decimal(15,2) 
order_amount:decimal(15,2) production_pending:decimal(15,2) invoiced:decimal(15,2) pending_invoiced:decimal(15,2) pending_payments:decimal(15,2) 
payments:decimal(15,2) hours:decimal(15,2) productivity:decimal(15,2) total_gross_margin:decimal(15,2) imputation_salary_costs:decimal(15,2) 
imputation_vendors_costs:decimal(15,2) percentage_gross_margin:decimal(15,2)

[agreements] Agreement *** Agreements : offer_id:bigint(20) unsigned start:date end:date warranty:varchar(120) certificate:tinyint(1) final:date 
launch_meeting:date order_number:varchar(120) group_id:bigint(20) unsigned title:text department_id:bigint(20) unsigned boss_id:bigint(20) unsigned 
registration:varchar(120) general_service:tinyint(1) client_id:bigint(20) unsigned service_level:bigint(20) unsigned zone_id:bigint(20) unsigned 
technical_closure:date not_stock:tinyint(1) estimated_end_date:date production_unit_id:bigint(20) unsigned

[alerts] Alert *** Alerts : title:varchar(120) message:text start:date end:date

[analysis_work_days_filter_fields] AnalysisWorkDaysFilterField *** AnalysisWorkDaysFilterFields : filter_id:bigint(20) unsigned field:varchar(120) 
value:longtext

[analysis_work_days_filters] AnalysisWorkDaysFilter *** AnalysisWorkDaysFilters : employee_id:bigint(20) unsigned name:varchar(120)

[annuities] Annuity *** Annuities : value_year:year(4) value:decimal(10,2) description:varchar(120) annuity_id:bigint(20) unsigned annuity_type:varchar(120) 
date:date

[area_department] AreaDepartment *** AreaDepartments : department_id:bigint(20) unsigned area_id:bigint(20) unsigned

[area_employee_responsible] AreaEmployeeResponsible *** AreaEmployeeResponsibles : area_id:bigint(20) unsigned employee_id:bigint(20) unsigned

[area_job_position] AreaJobPosition *** AreaJobPositions : job_position_id:bigint(20) unsigned area_id:bigint(20) unsigned

[area_production_unit] AreaProductionUnit *** AreaProductionUnits : area_id:bigint(20) unsigned production_unit_id:bigint(20) unsigned

[area_section] AreaSection *** AreaSections : area_id:bigint(20) unsigned section_id:bigint(20) unsigned

[areas] Area *** Areas : boss_id:bigint(20) unsigned name:varchar(255)

[assigned_epis] AssignedEpi *** AssignedEpis : employee_id:bigint(20) unsigned epi_id:bigint(20) unsigned delivery:date return:date return_status:varchar(120)

[assigned_trainings] AssignedTraining *** AssignedTrainings : employee_id:bigint(20) unsigned training_id:bigint(20) unsigned certification:date deadline:date 
training_date:date years_to_expire:varchar(120) to_program:tinyint(1) types_training_id:bigint(20) unsigned training_periodicity:varchar(120) renewal_Date:date

[assignment_inventories] AssignmentInventory *** AssignmentInventories : employee_id:bigint(20) unsigned computer_id:bigint(20) unsigned license_id:bigint(20) 
unsigned date_equipment:date date_license:date

[authorizations] Authorization *** Authorizations : employee_id:bigint(20) unsigned type:varchar(120) observations:varchar(120)

[authorized] Authorized *** Authorizeds : boss:tinyint(1) imputation:tinyint(1) employee_id:bigint(20) unsigned authorization_id:bigint(20) unsigned 
authorization_type:varchar(120) parent_id:bigint(20) unsigned parent_type:varchar(120)

[bases] Base *** Bases : tax_base:decimal(8,2) percentage_iva:decimal(8,2) percentage_irpf:decimal(8,2) amount_iva:decimal(8,2) amount_irpf:decimal(8,2) 
base_id:bigint(20) unsigned base_type:varchar(120)

[bidding_costs] BiddingCost *** BiddingCosts : offer_id:bigint(20) unsigned department_id:bigint(20) unsigned name:varchar(120) visa:decimal(8,2) 
margin_outsourcing:decimal(8,2) gg:decimal(8,2) margin:decimal(8,2) margin_commercial:decimal(8,2) observations:varchar(120) approved:date denied:date 
reason_denied:text number:int(11) review:date validate:date validate_assistant:date review_id:bigint(20) unsigned tender_price_with_vat:decimal(8,2) 
tender_price_without_vat:decimal(8,2)

[bill_client_certification] BillClientCertification *** BillClientCertifications : bill_id:bigint(20) unsigned certification_id:bigint(20) unsigned 
percentage:decimal(20,14)

[bill_counters] BillCounter *** BillCounters : serie_id:bigint(20) unsigned year:int(11) last_number:int(10) unsigned

[bill_cycle] BillCycle *** BillCycles : bill_id:bigint(20) unsigned cycle_id:bigint(20) unsigned percentage:decimal(20,14) employee_id:bigint(20) unsigned

[bill_transaction] BillTransaction *** BillTransactions : bill_id:bigint(20) unsigned transaction_id:bigint(20) unsigned percentage:decimal(20,14)

[bills] Bill *** Bills : vendor_id:bigint(20) unsigned billing:date date_a3:date description:varchar(120) description_sii:varchar(999) expiration:date 
immobilized:varchar(120) tax_base:decimal(8,2) supplied:decimal(8,2) percentage_iva:decimal(8,2) percentage_irpf:decimal(8,2) payment:date type:varchar(120) 
date_sii:varchar(120) note:varchar(999) number:int(11) status:varchar(120) method_id:bigint(20) unsigned group_id:bigint(20) unsigned amount_iva:decimal(8,2) 
amount_irpf:decimal(8,2) number_invoice:varchar(120) before_imputation:tinyint(1) not_reporting:tinyint(1) posting_date:date company_id:bigint(20) unsigned 
date_imputation:date a3_payment:date igic:varchar(120) not_recurrent:tinyint(1) iva_deduction:decimal(8,2) payment_employee:tinyint(1) 
base_deductible:varchar(999) subgroup_id:bigint(20) unsigned concept_id:bigint(20) unsigned

[bills_clients] BillsClient *** BillsClients : client_id:bigint(20) unsigned date_bill:date a3:date sii:varchar(120) expiration:date percentage_iva:decimal(8,2)
payment:varchar(120) date_payment:date note:varchar(500) operation_type:varchar(120) warranty:decimal(10,2) recover_warranty:date guarantee_payment:date 
number:int(11) order:varchar(500) confirmed:varchar(120) description:text date_sii:date canceled_id:bigint(20) department_id:bigint(20) unsigned 
amount_iva:decimal(8,2) serie_id:bigint(20) unsigned canceled:tinyint(1) company_id:bigint(20) unsigned a3_payment:date a3_guarantee:date year:varchar(2)

[booking_rooms] BookingRoom *** BookingRooms : employee_id:bigint(20) unsigned room_id:bigint(20) unsigned booking_date:date observations:text subject:text 
external:tinyint(1) number_of_person:varchar(120) hours:text

[bookings] Booking *** Bookings : date:date employee_id:bigint(20) unsigned table_id:bigint(20) unsigned

[buttons] Button *** Buttons : type:varchar(255) name:varchar(255) icon:varchar(255) category:varchar(255)

[calendar_days] CalendarDay *** CalendarDays : calendar_id:bigint(20) unsigned workday_id:bigint(20) unsigned date:date

[calendar_employee_days] CalendarEmployeeDay *** CalendarEmployeeDays : calendar_id:bigint(20) unsigned employee_id:bigint(20) unsigned workday_id:bigint(20) 
unsigned date:date

[calendar_office_days] CalendarOfficeDay *** CalendarOfficeDays : calendar_id:bigint(20) unsigned office_id:bigint(20) unsigned workday_id:bigint(20) unsigned 
date:date

[calendars] Calendar *** Calendars : year:varchar(255) description:varchar(255)

[car_assignments] CarAssignment *** CarAssignments : type:varchar(120) pick:date delivery_address:varchar(120) return_address:varchar(120) observations:text 
actual_delivery:date km_year:decimal(8,2) months_hiring:int(11) request_id:bigint(20) unsigned modality:varchar(120) return_date:date denied:date approved:date 
amount:decimal(8,2) registration:varchar(120) brand:varchar(120) renting:tinyint(1) share:tinyint(1) start_share:date end_share:date

[cars] Car *** Cars : company_id:bigint(20) unsigned employee_id:bigint(20) unsigned registration:varchar(120) modality:varchar(120) brand:varchar(120) 
model:varchar(120) km_contrated:decimal(8,2) fuel_type:varchar(120) sol_red:varchar(120) price:decimal(8,2) provider:varchar(120) type:varchar(120) start:date 
end:date assignation:tinyint(1) department_id:bigint(20) unsigned area_id:bigint(20) unsigned office_id:bigint(20) unsigned usage:varchar(120) 
boss_id:bigint(20) unsigned assignment:tinyint(1) sharing:varchar(120) end_agreement:date production_unit_id:bigint(20) unsigned

[category_employee] CategoryEmployee *** CategoryEmployees : employee_id:bigint(20) unsigned value:varchar(255) start:date end:date active:tinyint(1)

[certifications] Certification *** Certifications : production_id:bigint(20) unsigned bill_id:bigint(20) unsigned amount:decimal(8,2) type:varchar(120) 
observations:text note_accounting:varchar(800) stock:tinyint(1)

[classification_cost] ClassificationCost *** ClassificationCosts : date:date classification_id:bigint(20) unsigned type:varchar(120) cost:decimal(20,10) 
imputation_id:bigint(20) unsigned imputation_type:varchar(120) parent_id:bigint(20) unsigned parent_type:varchar(120) is_service:tinyint(1) 
service_level:bigint(20) unsigned group_id:bigint(20) unsigned department_id:bigint(20) unsigned company_id:bigint(20) unsigned

[classifications] Classification *** Classifications : name:varchar(120) description:text parent_id:bigint(20) unsigned type:varchar(120) hidden:tinyint(1) 
locked:tinyint(1)

[clients] Client *** Clients : name:varchar(120) type:varchar(120) platform:text adress:text phone:text city:varchar(120) description:text nif:text 
nif_hash:varchar(64) fiscal_name:text fiscal_address:text zone:varchar(120) department_id:bigint(20) unsigned web:text discard_date:date discard_reason:text 
sub_area_id:bigint(20) unsigned typology_id:bigint(20) unsigned ledger_account:text email:text sector_id:bigint(20) unsigned manager_id:bigint(20) unsigned 
country_id:bigint(20) unsigned production_unit_id:bigint(20) unsigned

[closing_months] ClosingMonth *** ClosingMonths : month:date closing:date description:varchar(120) active:tinyint(1) company_id:bigint(20) unsigned type:text

[closing_years] ClosingYear *** ClosingYears : year:year(4) closing:date description:varchar(120) type:varchar(120)

[collaborator_bills] CollaboratorBill *** CollaboratorBills : employee_id:bigint(20) unsigned department_id:bigint(20) unsigned bill_id:bigint(20) unsigned 
percentage:decimal(8,2) observations:varchar(700)

[collaborator_productions] CollaboratorProduction *** CollaboratorProductions : employee_id:bigint(20) unsigned department_id:bigint(20) unsigned 
production_id:bigint(20) unsigned accept:datetime percentage:decimal(8,2) observations:varchar(700)

[companies] Company *** Companies : name:varchar(120) description:varchar(120) uts:tinyint(1) abbreviation:varchar(120) participation:decimal(8,2) cif:text 
nomenclature:varchar(120) company_group_id:bigint(20) unsigned

[company_antiquity_payments] CompanyAntiquityPayment *** CompanyAntiquityPayments : company_id:bigint(20) unsigned payment_factor:int(11)

[company_clients] CompanyClient *** CompanyClients : company_id:bigint(20) unsigned client_id:bigint(20) unsigned

[company_groups] CompanyGroup *** CompanyGroups : name:text description:text

[company_user_permissions] CompanyUserPermission *** CompanyUserPermissions : user_id:bigint(20) unsigned company_id:bigint(20) unsigned

[company_vendors] CompanyVendor *** CompanyVendors : company_id:bigint(20) unsigned vendor_id:bigint(20) unsigned

[computer_others] ComputerOther *** ComputerOthers : employee_id:bigint(20) unsigned type:varchar(120) brand:varchar(120) serial_code:varchar(120) 
start:timestamp end:timestamp observations:text reason_end:varchar(120)

[computers] Computer *** Computers : serial_code:varchar(120) type:varchar(120) model:varchar(120) processor:varchar(120) ram:varchar(120) location:varchar(120)
start:timestamp end:timestamp reason_end:varchar(120) repaired:tinyint(1) observations:text

[computing_requests] ComputingRequest *** ComputingRequests : request_id:bigint(20) unsigned type:varchar(120) reason:text description:text observations:text 
denied:date approved:date folders:varchar(999) software:varchar(999)

[concepts] Concept *** Concepts : description:varchar(2000) concept_id:bigint(20) unsigned concept_type:varchar(120)

[conciliation_supplieds] ConciliationSupplied *** ConciliationSupplieds : movement:varchar(800) payment:date value:date others:varchar(800) amount:decimal(10,2)
balance:decimal(10,2) supplied_id:bigint(20) unsigned slug:varchar(120) method_id:bigint(20) unsigned

[confirmings] Confirming *** Confirmings : description:varchar(120) total:decimal(8,2) method_id:bigint(20) unsigned number:int(11)

[contacts] Contact *** Contacts : client_id:bigint(20) unsigned name:varchar(120) position:varchar(120) phone:varchar(120) phone_movil:varchar(120) 
email:varchar(120) description:text manager_id:bigint(20) unsigned

[contract_employee_supplied] ContractEmployeeSupplied *** ContractEmployeeSupplieds : manager_id:bigint(20) unsigned contract_id:bigint(20) unsigned

[contracts] Contract *** Contracts : employee_id:bigint(20) unsigned type:varchar(200) start:date end:date reason_end:varchar(255) observations_end:varchar(600)
category:varchar(255) reason_temporality:varchar(500) percentage_workday:varchar(255) active:tinyint(1) agreed_conditions:varchar(255) end_test:date 
guardiana_legal:tinyint(1) type_id:bigint(20) unsigned

[contracts_supplied] ContractsSupplied *** ContractsSupplieds : name:varchar(120)

[cost_not_invoices] CostNotInvoice *** CostNotInvoices : type:varchar(120) amount:decimal(8,2) payment:date imputation:date description:varchar(120) 
notes:varchar(120) method_id:bigint(20) unsigned company_id:bigint(20) unsigned group_id:bigint(20) unsigned subgroup_id:bigint(20) unsigned 
concept_id:bigint(20) unsigned

[cost_period_closures] CostPeriodClosure *** CostPeriodClosures : company_id:bigint(20) unsigned period:date is_closed:tinyint(1) closed_by:bigint(20) unsigned 
closed_at:timestamp reopened_by:bigint(20) unsigned reopened_at:timestamp

[cost_sheet_expenses] CostSheetExpense *** CostSheetExpenses : bidding_id:bigint(20) unsigned profile:varchar(800) price:decimal(8,2) quantity:int(11) 
percentage:decimal(8,2) cost_id:bigint(20) unsigned cost_type:varchar(120) direct:tinyint(1)

[cost_sheets] CostSheet *** CostSheets : date:date type:varchar(120) amount:decimal(20,10) is_service:tinyint(1) group_id:bigint(20) unsigned 
department_id:bigint(20) unsigned cost_id:bigint(20) unsigned cost_type:varchar(120) service_level:bigint(20) unsigned parent_id:bigint(20) unsigned 
parent_type:varchar(120) total_production:decimal(20,10) production:decimal(20,10) production_ute:decimal(20,10) production_export:decimal(20,10) 
production_export_ute:decimal(20,10) total_imputation:decimal(20,10) imputation:decimal(20,10) imputation_other_departments:decimal(20,10) cash:decimal(20,10) 
ticket:decimal(20,10) vendor:decimal(20,10) structure_services:decimal(20,10) vendor_si_services:decimal(20,10) vendor_nr_services:decimal(20,10) 
interns_services:decimal(20,10) direction_services:decimal(20,10) imputation_services:decimal(20,10) temporal_services:decimal(20,10) 
cash_services:decimal(20,10) ticket_services:decimal(20,10) vendor_services:decimal(20,10) lows_rrhh_services:decimal(20,10) 
permissions_rrhh_services:decimal(20,10) holidays_rrhh_services:decimal(20,10) not_times_rrhh_services:decimal(20,10) imputation_department:decimal(20,10) 
temporal_department:decimal(20,10) cash_department:decimal(20,10) ticket_department:decimal(20,10) vendor_department:decimal(20,10) 
lows_rrhh_department:decimal(20,10) permissions_rrhh_department:decimal(20,10) holidays_rrhh_department:decimal(20,10) not_times_rrhh_department:decimal(20,10) 
imputation_group:decimal(20,10) cash_group:decimal(20,10) ticket_group:decimal(20,10) vendor_group:decimal(20,10) imputation_agreement:decimal(20,10) 
cash_agreement:decimal(20,10) ticket_agreement:decimal(20,10) vendor_agreement:decimal(20,10)

[cost_structures] CostStructure *** CostStructures : month:date value:decimal(10,2) employee_id:bigint(20) unsigned

[cost_value_assignment] CostValueAssignment *** CostValueAssignments : value:int(11) personal_cost_id:bigint(20) unsigned equipment_cost_id:bigint(20) unsigned

[cost_vendor_employees] CostVendorEmployee *** CostVendorEmployees : date:date amount:decimal(20,10) cost_id:bigint(20) unsigned cost_type:varchar(120) 
cost_employee_id:bigint(20) unsigned percentage:decimal(8,2) bill_id:bigint(20) unsigned employee_id:bigint(20) unsigned

[costs] Cost *** Costs : employee_id:bigint(20) unsigned month:int(11) year:int(11) value:varchar(900)

[costs_company] CostsCompany *** CostsCompanies : date:date structure_services:decimal(20,10) vendor_nr_services:decimal(20,10) total_imputation:decimal(20,10) 
vendor_iplan:decimal(20,10) vendor_ingip:decimal(20,10) vendor_ute:decimal(20,10) cash:decimal(20,10) ticket:decimal(20,10) vendor_si_services:decimal(20,10) 
imputation_services:decimal(20,10) lows_rrhh_services:decimal(20,10) permissions_rrhh_services:decimal(20,10) holidays_rrhh_services:decimal(20,10) 
not_times_rrhh_services:decimal(20,10) temporal_services:decimal(20,10) direction_services:decimal(20,10) interns_services:decimal(20,10) 
vendor_services:decimal(20,10) cash_services:decimal(20,10) ticket_services:decimal(20,10) imputation_department:decimal(20,10) 
lows_rrhh_department:decimal(20,10) permissions_rrhh_department:decimal(20,10) holidays_rrhh_department:decimal(20,10) not_times_rrhh_department:decimal(20,10) 
temporal_department:decimal(20,10) vendor_department:decimal(20,10) cash_department:decimal(20,10) ticket_department:decimal(20,10) 
imputation_group:decimal(20,10) vendor_group:decimal(20,10) cash_group:decimal(20,10) ticket_group:decimal(20,10) imputation_agreement:decimal(20,10) 
vendor_agreement:decimal(20,10) cash_agreement:decimal(20,10) ticket_agreement:decimal(20,10) production_iplan:decimal(20,10) production_ingip:decimal(20,10) 
production_ute:decimal(20,10)

[costs_departments] CostsDepartment *** CostsDepartments : date:date type:varchar(120) department_id:bigint(20) unsigned group_id:bigint(20) unsigned 
imputation:decimal(20,10) imputation_other_departments:decimal(20,10) vendor_iplan:decimal(20,10) vendor_ingip:decimal(20,10) vendor_ute:decimal(20,10) 
cash:decimal(20,10) ticket:decimal(20,10) imputation_services:decimal(20,10) lows_rrhh_services:decimal(20,10) permissions_rrhh_services:decimal(20,10) 
holidays_rrhh_services:decimal(20,10) not_times_rrhh_services:decimal(20,10) temporal_services:decimal(20,10) direction_services:decimal(20,10) 
interns_services:decimal(20,10) vendor_services:decimal(20,10) vendor_si_services:decimal(20,10) vendor_nr_services:decimal(20,10) 
structure_services:decimal(20,10) cash_services:decimal(20,10) ticket_services:decimal(20,10) imputation_department:decimal(20,10) 
lows_rrhh_department:decimal(20,10) permissions_rrhh_department:decimal(20,10) holidays_rrhh_department:decimal(20,10) not_times_rrhh_department:decimal(20,10) 
temporal_department:decimal(20,10) vendor_department:decimal(20,10) cash_department:decimal(20,10) ticket_department:decimal(20,10) 
imputation_group:decimal(20,10) vendor_group:decimal(20,10) cash_group:decimal(20,10) ticket_group:decimal(20,10) imputation_agreement:decimal(20,10) 
vendor_agreement:decimal(20,10) cash_agreement:decimal(20,10) ticket_agreement:decimal(20,10) production_iplan:decimal(20,10) production_ingip:decimal(20,10) 
production_ute:decimal(20,10) production_export:decimal(20,10) production_import:decimal(20,10)

[costs_employees_bills] CostsEmployeesBill *** CostsEmployeesBills : employee_id:bigint(20) unsigned bill_id:bigint(20) unsigned amount:decimal(10,2)

[costs_months] CostsMonth *** CostsMonths : type:varchar(120) date:date amount:decimal(20,10) department_id:bigint(20) unsigned group_id:bigint(20) unsigned 
category:varchar(120)

[costs_ss_company] CostsSsCompany *** CostsSsCompanies : value:decimal(8,2) start:date end:date labor_agreement_id:bigint(20) unsigned observations:varchar(999)
type:varchar(120)

[countries] Country *** Countries : name:varchar(120) description:text

[cycle_request] CycleRequest *** CycleRequests : cycle_id:bigint(20) unsigned request_id:bigint(20) unsigned

[cycles] Cycle *** Cycles : employee_id:bigint(20) unsigned type_id:bigint(20) unsigned number:int(11) description:text urgent:tinyint(1) 
observations:varchar(999) document_review:date process:date approved_admin:date denied_admin:date reason_denied:varchar(120) amount_production:decimal(8,2) 
sign_budget:tinyint(1) recurring_provider:tinyint(1) request_id:bigint(20) unsigned reason_unique_vendor:varchar(999) payment:varchar(120) 
reason_payment:varchar(120) department_id:bigint(20) unsigned office_id:bigint(20) unsigned process_vendor:date endowment:tinyint(1) start_endowment:date 
end_endowment:date endowment_id:bigint(20) unsigned title:text manager_id:bigint(20) unsigned training:tinyint(1) end:date reason_for_closure:text 
approved_rrhh:date denied_rrhh:date reason_denied_rrhh:text training_plan:tinyint(1) subcontractor:tinyint(1) prl:tinyint(1) end_service:date 
cancellation_request:date cancellation_reason:text cancellation_vendor:date modify_amount_request:date reason_modify_amount_request:text 
accept_amount_vendor:date denied_amount_vendor:date structural:tinyint(1) start_structural:date end_structural:date structural_id:bigint(20) unsigned 
contrat_reference:text type_modify_request:varchar(120) reason_denied_amount:text company_id:bigint(20) unsigned production_unit_id:bigint(20) unsigned

[days_holidays] DaysHoliday *** DaysHolidays : day:date

[department_bill] DepartmentBill *** DepartmentBills : name:varchar(120) description:varchar(120)

[department_offer] DepartmentOffer *** DepartmentOffers : department_id:bigint(20) unsigned offer_id:bigint(20) unsigned

[department_projecte] DepartmentProjecte *** DepartmentProjectes : department_id:bigint(20) unsigned projecte_id:bigint(20) unsigned

[department_prospection] DepartmentProspection *** DepartmentProspections : department_id:bigint(20) unsigned prospection_id:bigint(20) unsigned

[department_service] DepartmentService *** DepartmentServices : department_id:bigint(20) unsigned service_id:bigint(20) unsigned

[departments] Department *** Departments : boss_id:bigint(20) unsigned name:varchar(255) is_productive:tinyint(1)

[distributions_employees] DistributionsEmployee *** DistributionsEmployees : date:date days_laborables:decimal(8,2) lows:decimal(20,10) 
permissions:decimal(20,10) holidays:decimal(20,10) not_times:decimal(20,10) times:decimal(20,10) cost:decimal(20,10) employee_id:bigint(20) unsigned

[document_template_types] DocumentTemplateType *** DocumentTemplateTypes : name:text description:text

[document_templates] DocumentTemplate *** DocumentTemplates : company_id:bigint(20) unsigned document_template_type_id:bigint(20) unsigned name:text 
file_path:text public_url:text absolute_url:text file_name:text file_extension:text is_default:tinyint(1)

[email_employee] EmailEmployee *** EmailEmployees : employee_id:bigint(20) unsigned email_id:bigint(20) unsigned

[emails] Email *** Emails : name:varchar(120) description:varchar(120) slug:varchar(120) section:varchar(120)

[employee_bank_accounts] EmployeeBankAccount *** EmployeeBankAccounts : account_number:varchar(120) start:date end:date employee_id:bigint(20) unsigned 
observations:varchar(800)

[employee_cars] EmployeeCar *** EmployeeCars : employee_id:bigint(20) unsigned car_id:bigint(20) unsigned assignment_id:bigint(20) unsigned active:tinyint(1) 
start:date end:date acceptance:date reason_end:varchar(800) receiver_id:bigint(20) unsigned part:varchar(900)

[employee_holiday_manual_assignments] EmployeeHolidayManualAssignment *** EmployeeHolidayManualAssignments : employee_id:bigint(20) unsigned year:int(11) 
days:int(10) unsigned reason:text created_by:bigint(20) unsigned updated_by:bigint(20) unsigned deleted_by:bigint(20) unsigned active_unique_key:tinyint(4)

[employee_holidays] EmployeeHoliday *** EmployeeHolidays : year:int(11) employee_id:bigint(20) unsigned days:int(11)

[employee_lines] EmployeeLine *** EmployeeLines : employee_id:bigint(20) unsigned line_id:bigint(20) unsigned assignment_id:bigint(20) unsigned 
active:tinyint(1) start:date end:date acceptance:date reason_end:varchar(800) receiver_id:bigint(20) unsigned part:varchar(900)

[employee_offices] EmployeeOffice *** EmployeeOffices : employee_id:bigint(20) unsigned office_id:bigint(20) unsigned start:date end:date

[employee_payment_method] EmployeePaymentMethod *** EmployeePaymentMethods : manager_id:bigint(20) unsigned method_id:bigint(20) unsigned

[employee_phones] EmployeePhone *** EmployeePhones : employee_id:bigint(20) unsigned phone_id:bigint(20) unsigned assignment_id:bigint(20) unsigned 
active:tinyint(1) start:date end:date acceptance:date reason_end:varchar(800) receiver_id:bigint(20) unsigned part:varchar(900)

[employee_production_unit] EmployeeProductionUnit *** EmployeeProductionUnits : employee_id:bigint(20) unsigned production_unit_id:bigint(20) unsigned

[employee_profiles] EmployeeProfile *** EmployeeProfiles : employee_id:bigint(20) unsigned profile_id:bigint(20) unsigned

[employee_projecte] EmployeeProjecte *** EmployeeProjectes : employee_id:bigint(20) unsigned projecte_id:bigint(20) unsigned

[employee_serie_supplied] EmployeeSerieSupplied *** EmployeeSerieSupplieds : manager_id:bigint(20) unsigned serie_id:bigint(20) unsigned

[employee_zone] EmployeeZone *** EmployeeZones : zone_id:bigint(20) unsigned employee_id:bigint(20) unsigned

[employees] Employee *** Employees : user_id:bigint(20) unsigned name:varchar(255) last_name:varchar(255) telefono:varchar(255) type_document:text 
number_document:text number_document_hash:char(64) expiration_document:text social_security_number:text date_birthday:text gender:text disability:text 
grade_disability:text sons:text street:text floor:text code_postal:text city:text province:text account_number:text driving_license:text position:varchar(255) 
personal_email:text personal_phone_number:text office_id:bigint(20) unsigned active:tinyint(1) business_manager:tinyint(1) antiquity:date start:date end:date 
boss_id:bigint(20) unsigned my_holidays:int(11) department_id:bigint(20) unsigned area_id:bigint(20) unsigned section_id:bigint(20) unsigned 
last_holidays:int(11) planned_holidays:int(11) required:tinyint(1) company_id:bigint(20) unsigned extension:int(11) direction:tinyint(1) job_type:varchar(120) 
days_work_home:int(11) start_work_home:date position_id:bigint(20) unsigned technical:tinyint(1) location:varchar(120) product_boss_id:bigint(20) unsigned 
noc:text nationality:text rlt:tinyint(1) classification_id:bigint(20) unsigned sub_classification_id:bigint(20) unsigned work_sign_mobile:tinyint(1) 
talent_id:bigint(20) unsigned is_talent:tinyint(1) production_unit_id:bigint(20) unsigned

[employees_access_control] EmployeesAccessControl *** EmployeesAccessControls : type:text sub_type:text employee_id:bigint(20) unsigned active:tinyint(1)

[epi_requests] EpiRequest *** EpiRequests : request_id:bigint(20) unsigned types_epis_id:bigint(20) unsigned size:varchar(120) quantity:varchar(120) 
description:varchar(120) denied:date approved:date

[epi_suggestions] EpiSuggestion *** EpiSuggestions : employee_id:bigint(20) unsigned suggestion:text email_suggestion:timestamp answer:text 
email_answer:timestamp

[epis] Epi *** Epis : type_id:bigint(20) unsigned name:varchar(500) amount:decimal(8,2) substitution_id:bigint(20) last_revision:date mark:varchar(120) 
status:varchar(120) epi_code:varchar(120) vendor_code:varchar(120) type:varchar(120) last_calibration:date next_calibration:date quantity:bigint(20) 
next_review:date review:tinyint(1) expiration:varchar(120) serial_number:varchar(120) size:varchar(120) manufacturing_date:date lifetime:varchar(120) 
date_last_calibration:date date_next_revision:date date_expiration:date days_to_expire:varchar(120)

[epis_location] EpisLocation *** EpisLocations : office_id:bigint(20) unsigned epi_id:bigint(20) unsigned percentage:decimal(8,2) units:int(11)

[equipment_costs] EquipmentCost *** EquipmentCosts : concept:text daily_price:decimal(8,2)

[equipments] Equipment *** Equipments : employee_id:bigint(20) unsigned type:varchar(255) description:varchar(255) returned:tinyint(1)

[expense_group_classifications] ExpenseGroupClassification *** ExpenseGroupClassifications : group_id:bigint(20) unsigned subgroup_id:bigint(20) unsigned 
concept_id:bigint(20) unsigned classification_id:bigint(20) unsigned sub_classification_id:bigint(20) unsigned percentage:int(11)

[expense_group_vendor] ExpenseGroupVendor *** ExpenseGroupVendors : vendor_id:bigint(20) unsigned expense_group_id:bigint(20) unsigned

[expense_groups] ExpenseGroup *** ExpenseGroups : name:varchar(120) description:varchar(120) parent_id:bigint(20) unsigned ticket:tinyint(1) active:tinyint(1)

[experiences] Experience *** Experiences : employee_id:bigint(20) unsigned position:varchar(255) start:date end:date city:varchar(255) company:varchar(255) 
description:varchar(255)

[extensions] Extension *** Extensions : title:varchar(120) start:date end:date description:varchar(120) extension_id:bigint(20) unsigned 
extension_type:varchar(120)

[failed_jobs] FailedJob *** FailedJobs : connection:text queue:text payload:longtext exception:longtext failed_at:timestamp

[files] File *** Files : path:varchar(500) type:varchar(120) file_id:bigint(20) unsigned file_type:varchar(120) title:varchar(120) folder:varchar(120) 
name:varchar(120) url:text

[finances] Finance *** Finances : document_type:varchar(120) start_date:date expiration_date:date amount:decimal(10,2) type_interest_disposed:decimal(8,2) 
type_interest_not_disposed:decimal(8,2) description:varchar(120) organism:varchar(120) code:varchar(120) type:varchar(120) client_id:bigint(20) unsigned 
type_interest:decimal(8,2) opening_commission:decimal(8,2) study_commission:decimal(8,2) personal_guarantees:varchar(120) early_repayment_penalty:decimal(8,2) 
status:varchar(120) recovery_date:date vendor_id:bigint(20) unsigned method_id:bigint(20) unsigned organism_id:bigint(20) unsigned type_id:bigint(20) unsigned 
cancellation_date:date observations:varchar(120)

[formations] Formation *** Formations : employee_id:bigint(20) unsigned type:varchar(255) category:varchar(255) name:varchar(255) end:date city:varchar(255) 
homologation:tinyint(1) equivalence:varchar(120)

[fuels] Fuel *** Fuels : car_id:bigint(20) unsigned amount:decimal(8,2) card:varchar(120) date:date observations:varchar(120)

[general_costs] GeneralCost *** GeneralCosts : date:date imputation_id:bigint(20) unsigned imputation_type:varchar(120) parent_id:bigint(20) unsigned 
parent_type:varchar(120) is_service:tinyint(1) service_level:bigint(20) unsigned group_id:bigint(20) unsigned department_id:bigint(20) unsigned 
company_id:bigint(20) unsigned cost:decimal(20,10)

[groups] Group *** Groups : name:varchar(100) description:varchar(300) department_id:bigint(20) unsigned production_unit_id:bigint(20) unsigned

[holidays] Holiday *** Holidays : employee_id:bigint(20) unsigned calendar_id:bigint(20) unsigned description:varchar(255) approved:tinyint(1) 
date_approved:date days:varchar(800) days_denied:varchar(999)

[holidays_employees] HolidaysEmployee *** HolidaysEmployees : employee_id:bigint(20) unsigned year:int(11) value:decimal(8,2)

[hosting_assignments] HostingAssignment *** HostingAssignments : place:varchar(120) entry:date exit:date observations:varchar(999) booking:varchar(120) 
provider:varchar(120) amount:decimal(8,2) incidents:varchar(999) cancellation:tinyint(1) regime:varchar(120) accommodation_type:varchar(120) 
send_booking:tinyint(1) request_id:bigint(20) unsigned denied:date approved:date

[imputation_classifications] ImputationClassification *** ImputationClassifications : classification_id:bigint(20) unsigned sub_classification_id:bigint(20) 
unsigned percentage:decimal(20,14) imputation_id:bigint(20) unsigned imputation_type:varchar(120)

[imputation_global] ImputationGlobal *** ImputationGlobals : model_id:bigint(20) unsigned model_type:varchar(120) percentage:decimal(8,2) 
imputation_id:bigint(20) unsigned imputation_type:varchar(120)

[imputations] Imputation *** Imputations : active:tinyint(1) employee_id:bigint(20) unsigned imputation_id:bigint(20) unsigned imputation_type:varchar(120)

[imputations_bills] ImputationsBill *** ImputationsBills : bill_id:bigint(20) unsigned percentage:decimal(20,14) imputation_id:bigint(20) unsigned 
imputation_type:varchar(120)

[imputations_cars] ImputationsCar *** ImputationsCars : month:date car_id:bigint(20) unsigned percentage:decimal(20,14) imputation_id:bigint(20) unsigned 
imputation_type:varchar(120)

[imputations_cycles] ImputationsCycle *** ImputationsCycles : cycle_id:bigint(20) unsigned percentage:decimal(20,14) imputation_id:bigint(20) unsigned 
imputation_type:varchar(120)

[imputations_hostings] ImputationsHosting *** ImputationsHostings : hosting_id:bigint(20) unsigned percentage:decimal(20,14) imputation_id:bigint(20) unsigned 
imputation_type:varchar(120)

[imputations_lines] ImputationsLine *** ImputationsLines : month:date line_id:bigint(20) unsigned percentage:decimal(20,14) imputation_id:bigint(20) unsigned 
imputation_type:varchar(120)

[imputations_others] ImputationsOther *** ImputationsOthers : other_id:bigint(20) unsigned percentage:decimal(20,14) imputation_id:bigint(20) unsigned 
imputation_type:varchar(120)

[imputations_phones] ImputationsPhone *** ImputationsPhones : month:date phone_id:bigint(20) unsigned percentage:decimal(8,2) imputation_id:bigint(20) unsigned 
imputation_type:varchar(120)

[imputations_requests] ImputationsRequest *** ImputationsRequests : request_id:bigint(20) unsigned percentage:decimal(20,14) imputation_id:bigint(20) unsigned 
imputation_type:varchar(120)

[imputations_trips] ImputationsTrip *** ImputationsTrips : trip_id:bigint(20) unsigned percentage:decimal(20,14) imputation_id:bigint(20) unsigned 
imputation_type:varchar(120)

[imputations_vendors] ImputationsVendor *** ImputationsVendors : vendor_id:bigint(20) unsigned imputation_id:bigint(20) unsigned imputation_type:varchar(120)

[interview_states] InterviewState *** InterviewStates : name:varchar(120)

[interviews] Interview *** Interviews : request_id:bigint(20) unsigned name:varchar(120) date_proposal:date salary_expectation:int(11) salary_proposal:int(11) 
counteroffer:int(11) source:text state_id:bigint(20) unsigned

[inventory_costs] InventoryCost *** InventoryCosts : date:date amount:decimal(8,2) bill_id:bigint(20) unsigned card:varchar(120) observations:varchar(120) 
type:varchar(120) cost_id:bigint(20) unsigned cost_type:varchar(120) invoice_vendor:varchar(120)

[items] Item *** Items : concept:text amount:decimal(10,2) units:decimal(10,2) item_id:bigint(20) unsigned item_type:varchar(120)

[job_position_departments] JobPositionDepartment *** JobPositionDepartments : job_position_id:bigint(20) unsigned department_id:bigint(20) unsigned

[job_position_production_units] JobPositionProductionUnit *** JobPositionProductionUnits : job_position_id:bigint(20) unsigned production_unit_id:bigint(20) 
unsigned

[job_positions] JobPosition *** JobPositions : name:varchar(120) description:varchar(999)

[jobs] Job *** Jobs : queue:varchar(120) payload:longtext attempts:tinyint(3) unsigned reserved_at:int(10) unsigned available_at:int(10) unsigned

[k_values] KValue *** KValues : year:int(11) value:decimal(8,2)

[kilometres] Kilometre *** Kilometres : car_id:bigint(20) unsigned kms:decimal(8,2) date:date observations:varchar(120) employee_id:bigint(20) unsigned

[labor_agreements] LaborAgreement *** LaborAgreements : name:varchar(800) category:text

[laborables] Laborable *** Laborables : quantity:int(11) month:int(11) year:int(11)

[licenses] License *** Licenses : name:varchar(120) code:varchar(120) start:timestamp end:timestamp description:text company_id:bigint(20) unsigned

[lines] Line *** Lines : company_id:bigint(20) unsigned employee_id:bigint(20) unsigned number:varchar(32) extension:varchar(32) start:date end:date 
price:decimal(8,2) provider:varchar(120) assignation:tinyint(1)

[medical_reviews] MedicalReview *** MedicalReviews : scheduled_date:date review_date:date employee_id:bigint(20) unsigned renounce:varchar(120) 
obligatory:tinyint(1) years_to_expire:varchar(120) expiration:date time:varchar(120) address:text review_done:tinyint(1) result:varchar(120) 
next_review_date:date

[migrations] Migration *** Migrations : migration:varchar(255) batch:int(11)

[model_has_permissions] ModelHasPermission *** ModelHasPermissions : permission_id:bigint(20) unsigned model_type:varchar(255) model_id:bigint(20) unsigned

[model_has_roles] ModelHasRole *** ModelHasRoles : role_id:bigint(20) unsigned model_type:varchar(255) model_id:bigint(20) unsigned

[notification_employees] NotificationEmployee *** NotificationEmployees : notification_id:bigint(20) unsigned employee_id:bigint(20) unsigned read:tinyint(1)

[notifications] Notification *** Notifications : title:text description:text link:text

[oauth_access_tokens] OauthAccessToken *** OauthAccessTokens : user_id:bigint(20) unsigned client_id:bigint(20) unsigned name:varchar(255) scopes:text 
revoked:tinyint(1) expires_at:datetime

[oauth_auth_codes] OauthAuthCode *** OauthAuthCodes : user_id:bigint(20) unsigned client_id:bigint(20) unsigned scopes:text revoked:tinyint(1) 
expires_at:datetime

[oauth_clients] OauthClient *** OauthClients : user_id:bigint(20) unsigned name:varchar(255) secret:varchar(100) provider:varchar(255) redirect:text 
personal_access_client:tinyint(1) password_client:tinyint(1) revoked:tinyint(1)

[oauth_personal_access_clients] OauthPersonalAccessClient *** OauthPersonalAccessClients : client_id:bigint(20) unsigned

[oauth_refresh_tokens] OauthRefreshToken *** OauthRefreshTokens : access_token_id:varchar(100) revoked:tinyint(1) expires_at:datetime

[offer_annuities] OfferAnnuity *** OfferAnnuities : offer_id:bigint(20) unsigned year:int(11) initial_amount:decimal(15,2) current_amount:decimal(15,2) 
description:text

[offer_annuity_histories] OfferAnnuityHistory *** OfferAnnuityHistories : offer_annuity_id:bigint(20) unsigned amount:decimal(15,2) description:text

[offer_production_unit] OfferProductionUnit *** OfferProductionUnits : offer_id:bigint(20) unsigned production_unit_id:bigint(20) unsigned

[offer_reviews] OfferReview *** OfferReviews : offer_id:bigint(20) unsigned bidding_id:bigint(20) unsigned reason:text

[offers] Offer *** Offers : boss_id:bigint(20) unsigned client_id:bigint(20) unsigned interlocutor_id:bigint(20) unsigned category:varchar(120) 
reference:longtext title:varchar(999) type:varchar(800) offer_preparation:date costs:varchar(120) ok_boss:date state:varchar(120) entry:date 
total_quoted:decimal(10,2) subscription_offer:date activation:date wording_offer:date delivery:date extension:tinyint(1) award_proposal:date code_cpv:longtext 
total_work:decimal(10,2) award_amount:decimal(15,2) final_award:date companies_presented:varchar(999) excluded_companies:varchar(999) award:tinyint(1) 
department_id:bigint(20) unsigned number:int(11) observations:longtext base_bidding:decimal(10,2) winning_company:varchar(500) company_id:bigint(20) unsigned 
group_id:bigint(20) unsigned production_unit_id:bigint(20) unsigned ppto_without_iva:decimal(10,2) annuity_amount:decimal(10,2) offer_link:varchar(999) 
submission_deadline:date geographical_area:varchar(250) link_sheets:varchar(999) reasons_not_to_show:varchar(500) details:text duration:text 
value_judgment:decimal(10,2) value_judgment_percentage:decimal(10,2) demand:tinyint(1) opening_link:varchar(999) max:decimal(10,2) half:decimal(10,2) 
iplan:decimal(10,2) max_2:decimal(10,2) awarded:decimal(10,2) iplan_2:decimal(10,2) award_date:date low:decimal(10,2) award_link:varchar(999) 
link_contract:varchar(999) contract_duration:varchar(500) order_amount:decimal(10,2) good_executation_certification:varchar(120) 
good_executation_certification_link:varchar(999) unit_price:text departure_date:date opening_date:date contract_date:date award_criteria:longtext 
warranty:longtext subcontract:longtext technical_team:longtext technical_solvency:longtext economic_solvency:text link_pptp:text link_pcap:text 
economic_score:longtext technical_score:longtext telematics_link:longtext link_platform:longtext pipeline:varchar(120) framework_contract:varchar(120) 
future_annuities:text estimated_end_date:date manager_id:bigint(20) unsigned annuities:text

[offers_cycles] OffersCycle *** OffersCycles : cycle_id:bigint(20) unsigned name:varchar(120) amount:decimal(10,2) choose:tinyint(1) observations:varchar(999) 
cif:varchar(120) conditions:varchar(999) vendor_id:bigint(20) unsigned method_payment:varchar(120) modify_amount:decimal(10,2) new_amount:decimal(10,2)

[office_tables] OfficeTable *** OfficeTables : name:varchar(250) office_id:bigint(20) unsigned end:date active:tinyint(1) start:date

[offices] Office *** Offices : company_id:bigint(20) unsigned name:varchar(255) address:varchar(255) phone_number:varchar(255) city:varchar(255)

[other_assignments] OtherAssignment *** OtherAssignments : name:varchar(120) description:text observations:text type_id:bigint(20) unsigned 
request_id:bigint(20) unsigned denied:date approved:date amount:decimal(10,2)

[outlook_signatures] OutlookSignature *** OutlookSignatures : employee_id:bigint(20) unsigned signature_name:varchar(120) last_name:varchar(120) 
name:varchar(120) job_position:varchar(120) area:varchar(120) department:varchar(120) address:varchar(120) phone_1:varchar(120) phone_2:varchar(120) 
email:varchar(120)

[overtime_hours] OvertimeHour *** OvertimeHours : employee_id:bigint(20) unsigned overtime_date:date hours:decimal(4,2)

[password_resets] PasswordReset *** PasswordResets : email:varchar(255) token:varchar(255)

[payment_method_transactions] PaymentMethodTransaction *** PaymentMethodTransactions : method_id:bigint(20) unsigned document_type:varchar(120) 
transfer_id:bigint(20) unsigned supplied_id:bigint(20) unsigned bill_id:bigint(20) unsigned vendor_id:bigint(20) unsigned type:varchar(120) concept:varchar(120)
amount:decimal(10,2) payment:date note:varchar(120) payment_type:varchar(120) ticket_id:bigint(20) unsigned block_1:tinyint(1) block_2:tinyint(1) 
imputation_id:bigint(20) unsigned imputation_type:varchar(120) balance:decimal(8,2) not_bill:tinyint(1) cost_id:bigint(20) unsigned company_id:bigint(20) 
unsigned

[payment_methods] PaymentMethod *** PaymentMethods : name:varchar(120) type:varchar(120) abbreviation:varchar(120) categories:varchar(120) boss_id:bigint(20) 
unsigned office_id:bigint(20) unsigned imputation_id:bigint(20) unsigned imputation_type:varchar(120) account_number:varchar(120)

[payments] Payment *** Payments : date:date value:decimal(10,2) payment_id:bigint(20) unsigned payment_type:varchar(120)

[pending_gross_margin_updates] PendingGrossMarginUpdate *** PendingGrossMarginUpdates : closing_month_id:bigint(20) unsigned scheduled_at:datetime

[percentage_employee] PercentageEmployee *** PercentageEmployees : employee_id:bigint(20) unsigned value:varchar(255) start:date end:date active:tinyint(1)

[percentages] Percentage *** Percentages : time_id:bigint(20) unsigned percentage:int(11) imputation_id:bigint(20) unsigned

[permission_department_users] PermissionDepartmentUser *** PermissionDepartmentUsers : permission_id:bigint(20) unsigned department_id:bigint(20) unsigned 
user_id:bigint(20) unsigned

[permission_production_unit_user] PermissionProductionUnitUser *** PermissionProductionUnitUsers : permission_id:bigint(20) unsigned 
production_unit_id:bigint(20) unsigned user_id:bigint(20) unsigned

[permissions] Permission *** Permissions : name:varchar(255) guard_name:varchar(255) description:varchar(255) categori:varchar(120) level:varchar(50)

[personal_costs] PersonalCost *** PersonalCosts : department_id:bigint(20) unsigned name:varchar(999) salary_base:decimal(8,2) year:int(11)

[phone_assignments] PhoneAssignment *** PhoneAssignments : type_work:varchar(120) terminal:tinyint(1) sim:tinyint(1) send_address:varchar(120) 
reason:varchar(120) observations:text request_id:bigint(20) unsigned office_id:bigint(20) unsigned home:tinyint(1) denied:date approved:date

[phones] Phone *** Phones : company_id:bigint(20) unsigned employee_id:bigint(20) unsigned type:varchar(120) office_id:bigint(20) unsigned 
registration:varchar(120) brand:varchar(120) model:varchar(120) imei:varchar(120) obsolete:tinyint(1) repair:tinyint(1) observations:varchar(120) 
provider:varchar(120) start:date end:date assignation:tinyint(1)

[plan_types] PlanType *** PlanTypes : name:varchar(120) description:text

[plans] Plan *** Plans : office_id:bigint(20) unsigned plan_type_id:bigint(20) unsigned file_name:text file_path:text file_url:text

[platforms] Platform *** Platforms : name:varchar(120) url:varchar(999) user:varchar(120) password:varchar(120) observations:varchar(999) date:date 
completed_tasks:varchar(800) company_id:bigint(20) unsigned

[prices] Price *** Prices : amount:decimal(8,2) name:varchar(120) description:varchar(120) approved:tinyint(1) price_id:bigint(20) unsigned 
price_type:varchar(120)

[production_sheets] ProductionSheet *** ProductionSheets : date:date production:decimal(10,2) description:varchar(120) sheet_id:bigint(20) unsigned 
sheet_type:varchar(120)

[production_unit_projecte] ProductionUnitProjecte *** ProductionUnitProjectes : production_unit_id:bigint(20) unsigned projecte_id:bigint(20) unsigned

[production_units] ProductionUnit *** ProductionUnits : name:varchar(120) description:text company_id:bigint(20) unsigned company_group_id:bigint(20) unsigned

[productions] Production *** Productions : date:date amount:decimal(20,10) department_id:bigint(20) unsigned group_id:bigint(20) unsigned quantity:int(11)

[profile_epis] ProfileEpi *** ProfileEpis : profile_id:bigint(20) unsigned epi_id:bigint(20) unsigned

[profile_types_epis] ProfileTypesEpi *** ProfileTypesEpis : profile_id:bigint(20) unsigned type_id:bigint(20) unsigned

[profile_types_trainings] ProfileTypesTraining *** ProfileTypesTrainings : profile_id:bigint(20) unsigned type_id:bigint(20) unsigned

[profiles] Profile *** Profiles : name:varchar(120) description:varchar(500) active:tinyint(1) medical_review_required:tinyint(1)

[projectes] Projecte *** Projectes : name:varchar(500) description:varchar(255) boss_id:bigint(20) unsigned projecte_id:bigint(20) unsigned 
projecte_type:varchar(120) imputation:tinyint(1) service_level:bigint(20) unsigned general_service:tinyint(1) end:date start:date estimated_end_date:date 
technical_closure:date

[prospection_production_unit] ProspectionProductionUnit *** ProspectionProductionUnits : prospection_id:bigint(20) unsigned production_unit_id:bigint(20) 
unsigned

[prospections] Prospection *** Prospections : boss_id:bigint(20) unsigned client_id:bigint(20) unsigned interlocutor_id:bigint(20) unsigned 
category:varchar(120) reference:varchar(120) title:varchar(999) type:varchar(800) offer_preparation:date costs:varchar(120) ok_boss:date state:varchar(120) 
entry:date total_quoted:decimal(10,2) subscription_offer:date activation:date wording_offer:date delivery:date extension:tinyint(1) award_proposal:date 
code_cpv:longtext total_work:varchar(120) award_amount:varchar(120) final_award:date companies_presented:varchar(120) excluded_companies:varchar(120) 
award:tinyint(1) department_id:bigint(20) unsigned observations:longtext base_bidding:decimal(10,2) winning_company:varchar(500) company_id:bigint(20) unsigned 
group_id:bigint(20) unsigned ppto_without_iva:decimal(10,2) annuity_amount:decimal(10,2) offer_link:varchar(999) submission_deadline:date 
geographical_area:varchar(250) link_sheets:varchar(999) reasons_not_to_show:varchar(500) details:text duration:text value_judgment:decimal(10,2) 
value_judgment_percentage:decimal(10,2) demand:tinyint(1) opening_link:varchar(999) max:decimal(10,2) half:decimal(10,2) iplan:decimal(10,2) max_2:decimal(10,2)
awarded:decimal(10,2) iplan_2:decimal(10,2) award_date:date low:decimal(10,2) award_link:varchar(999) link_contract:varchar(999) contract_duration:varchar(500) 
order_amount:decimal(10,2) good_executation_certification:varchar(120) good_executation_certification_link:varchar(999) unit_price:text departure_date:date 
opening_date:date contract_date:date send_report:tinyint(1) convert_to_offer:tinyint(1) approved:tinyint(1) reason_for_rejection:text award_criteria:longtext 
warranty:longtext subcontract:longtext technical_team:longtext technical_solvency:longtext economic_solvency:text link_pptp:text link_pcap:text 
economic_score:longtext technical_score:longtext telematics_link:longtext link_platform:longtext pipeline:varchar(120) manager_id:bigint(20) unsigned 
annuities:text description_reject:text production_unit_id:bigint(20) unsigned

[quality_control_survey_answer_employees] QualityControlSurveyAnswerEmployee *** QualityControlSurveyAnswerEmployees : created_by_id:bigint(20) unsigned 
question_id:bigint(20) unsigned answer_id:bigint(20) unsigned

[quality_control_survey_answers] QualityControlSurveyAnswer *** QualityControlSurveyAnswers : question_id:bigint(20) unsigned answer:text correct:tinyint(1)

[quality_control_survey_employees] QualityControlSurveyEmployee *** QualityControlSurveyEmployees : survey_id:bigint(20) unsigned employee_id:bigint(20) 
unsigned

[quality_control_survey_questions] QualityControlSurveyQuestion *** QualityControlSurveyQuestions : survey_id:bigint(20) unsigned question:text

[quality_control_surveys] QualityControlSurvey *** QualityControlSurveys : name:varchar(120) created_by_id:bigint(20) unsigned start_date:timestamp 
deadline:timestamp description:text link:text available:tinyint(1) closed:timestamp

[range_signatures] RangeSignature *** RangeSignatures : since:decimal(8,2) until:decimal(8,2) administration:tinyint(1) boss:tinyint(1) 
boss_department:tinyint(1) director:tinyint(1) manager:tinyint(1) observations:varchar(120) name:varchar(120)

[records] Record *** Records : date:date employee_id:bigint(20) unsigned record_id:bigint(20) unsigned record_type:varchar(120)

[report_configuration] ReportConfiguration *** ReportConfigurations : name:varchar(999) chosen_fields:text

[report_debugs] ReportDebug *** ReportDebugs : title:text url:text method:varchar(120) params:longtext status:varchar(120) context:varchar(120) read:tinyint(1)

[request_vendor_file_names] RequestVendorFileName *** RequestVendorFileNames : name:text description:text

[request_vendor_file_types] RequestVendorFileType *** RequestVendorFileTypes : file_name_id:bigint(20) unsigned type_id:bigint(20) unsigned

[request_vendor_files] RequestVendorFile *** RequestVendorFiles : file_name_id:bigint(20) unsigned request_vendor_id:bigint(20) unsigned link:text 
validated:tinyint(1) denied_reason:text filename:text validated_date:date url:text

[request_vendor_tokens] RequestVendorToken *** RequestVendorTokens : request_vendor_id:bigint(20) unsigned token:varchar(254) opened:timestamp 
caducity:timestamp

[request_vendor_types] RequestVendorType *** RequestVendorTypes : name:text description:text active:tinyint(1) show_terms:tinyint(1) terms:text

[request_vendors] RequestVendor *** RequestVendors : employee_id:bigint(20) unsigned name_vendor:text activity:text classification:text place_work:text 
date_work:date description_work:text name_fiscal:text cif:varchar(120) address:text postal_code:varchar(120) name_contact:varchar(120) 
email_contact:varchar(120) phone_contact:varchar(120) web_contact:text send_request:tinyint(1) approved:tinyint(1) request_documents:tinyint(1) 
completed_vendor:date code:char(36) observations:varchar(999) category_id:bigint(20) unsigned client:text description:text terms:tinyint(1) hire:tinyint(1) 
type_id:bigint(20) unsigned

[requests_administrations] RequestsAdministration *** RequestsAdministrations : applicant_id:bigint(20) unsigned applicant_department_id:bigint(20) unsigned 
applicant_office_id:bigint(20) unsigned beneficiary_id:bigint(20) unsigned department_id:bigint(20) unsigned office_id:bigint(20) unsigned 
observations:varchar(2000) denied:date approved:date denied_admin:date approved_admin:date number:int(11) process:date denied_direction:date 
approved_direction:date boss_id:bigint(20) unsigned new_incorporation:tinyint(1) cancellation_date:date cancellation_reason:varchar(500) 
applicant_production_unit_id:bigint(20) unsigned beneficiary_production_unit_id:bigint(20) unsigned

[requests_categories] RequestsCategory *** RequestsCategories : name:text description:text active:tinyint(1)

[requests_people] RequestsPerson *** RequestsPeople : recruitment_need:varchar(120) position:varchar(120) area_id:bigint(20) unsigned 
request_reason:varchar(120) substitute_id:bigint(20) unsigned type_of_contract:varchar(120) duration:varchar(120) office_id:bigint(20) unsigned 
workplace:varchar(120) boss_id:bigint(20) unsigned welcome_id:bigint(20) unsigned section_id:bigint(20) unsigned boss_product_id:bigint(20) unsigned 
request_id:bigint(20) request_type:varchar(120) employee_id:bigint(20) unsigned department_id:bigint(20) unsigned boss_department_id:bigint(20) unsigned 
number:int(11) observations:varchar(800) minimum_degree_required:varchar(800) desirable_degree:varchar(800) requires_signing_projects:tinyint(1) 
experience_time:varchar(120) other_requirements:varchar(800) functions_position:varchar(999) field_work:tinyint(1) preventive_resource:tinyint(1) 
minimum_salary:decimal(8,2) maximum_salary:decimal(8,2) productive_forecast:decimal(8,2) denied:date denied_id:bigint(20) unsigned reason_denied:varchar(800) 
approved_boss_department:date approved_rrhh:date approved_management:date tutor_id:bigint(20) unsigned position_id:bigint(20) unsigned 
production_unit_id:bigint(20) unsigned boss_production_unit_id:bigint(20) unsigned type_of_visit:varchar(120) special_training:tinyint(1) 
training_type:varchar(120) job_type:varchar(120) reason_id:bigint(20) unsigned type_id:bigint(20) unsigned specific_programs:text modality:varchar(120) 
process:date recluter_id:bigint(20) unsigned reference:varchar(120) creator_id:bigint(20) unsigned state_id:bigint(20) unsigned priority_id:bigint(20) unsigned 
comments:text sharepoint_folders:text

[requests_people_priorities] RequestsPeoplePriority *** RequestsPeoplePriorities : order:int(11) name:varchar(120)

[requests_people_states] RequestsPeopleState *** RequestsPeopleStates : order:int(11) name:varchar(120)

[role_has_permissions] RoleHasPermission *** RoleHasPermissions : permission_id:bigint(20) unsigned role_id:bigint(20) unsigned

[roles] Role *** Roles : name:varchar(255) guard_name:varchar(255) description:varchar(255) categori:varchar(120)

[rooms] Room *** Rooms : name:text description:text active:tinyint(1) capacity:varchar(120) block_start:date block_end:date color:varchar(120) 
office_id:bigint(20) unsigned wifi:text

[salaries] Salary *** Salaries : employee_id:bigint(20) unsigned start:date end:date net_salary:decimal(8,2) supplement_charge:decimal(8,2) 
other_complement_1:decimal(8,2) other_complement_2:decimal(8,2) kind_car:decimal(8,2) kind_insurance:decimal(8,2) kind_house:decimal(8,2) 
other_kind:decimal(8,2) other_costs:decimal(8,2) insurance_compensation:decimal(8,2) other_compensation:decimal(8,2)

[salaries_base] SalariesBase *** SalariesBases : category:varchar(120) value:decimal(8,2) start:date end:date

[searches] Search *** Searches : name:varchar(120) url:varchar(999) date:date periodicity:varchar(120) community:varchar(120)

[sections] Section *** Sections : boss_id:bigint(20) unsigned name:varchar(255) production_unit_id:bigint(20) unsigned

[sectors] Sector *** Sectors : name:varchar(999) description:text

[select_prospections] SelectProspection *** SelectProspections : name:varchar(120) description:text active:tinyint(1)

[select_requests_people] SelectRequestsPerson *** SelectRequestsPeople : name:text description:text active:tinyint(1) type:varchar(120)

[selects_clients] SelectsClient *** SelectsClients : name:varchar(120) type:varchar(120) department_id:bigint(20) unsigned production_unit_id:bigint(20) 
unsigned

[selects_finances] SelectsFinance *** SelectsFinances : type:varchar(120) name:varchar(120)

[selects_supplied] SelectsSupplied *** SelectsSupplieds : type:varchar(120) name:varchar(120)

[selects_vendors] SelectsVendor *** SelectsVendors : name:decimal(8,2) type:varchar(120)

[serie_c] SerieC *** SerieCs : date:date amount:decimal(10,2) description:varchar(120)

[series] Series *** Series : contract_id:bigint(20) unsigned name:varchar(120) name_short:varchar(120) description:varchar(120) year:varchar(120) 
account_receivable:varchar(120)

[series_accounts] SeriesAccount *** SeriesAccounts : serie_id:bigint(20) unsigned year:int(11) number:varchar(120) description:varchar(120)

[series_bill] SeriesBill *** SeriesBills : serie:varchar(120) description:varchar(120) company_id:bigint(20) unsigned corrective:tinyint(1)

[services] Service *** Services : boss_id:bigint(20) unsigned name:varchar(120) description:varchar(120) start:date end:date department_id:bigint(20) unsigned 
group_id:bigint(20) unsigned production_unit_id:bigint(20) unsigned

[signatures] Signature *** Signatures : employee_id:bigint(20) unsigned sign:datetime signature_id:bigint(20) unsigned signature_type:varchar(120) 
priority:int(11)

[skills] Skill *** Skills : employee_id:bigint(20) unsigned type:varchar(255) percentage:varchar(255) description:varchar(255)

[social_security] SocialSecurity *** SocialSecurities : year:year(4) value:decimal(8,2)

[status] Status *** Statuses : delivery:date return_date:date active:tinyint(1) status:varchar(120) employee_id:bigint(20) unsigned manufacturing_date:date 
epi_id:bigint(20) unsigned type:varchar(120) units:varchar(120) epiOriginLocation_id:bigint(20) unsigned epiDestinationLocation_id:bigint(20) unsigned 
returned:timestamp

[summer_day_setting_office] SummerDaySettingOffice *** SummerDaySettingOffices : summer_day_setting_id:bigint(20) unsigned office_id:bigint(20) unsigned

[summer_day_settings] SummerDaySetting *** SummerDaySettings : year:year(4) start:date end:date active:tinyint(1) observations:text company_id:bigint(20) 
unsigned workday_id:bigint(20) unsigned days:int(11)

[supplieds] Supplied *** Supplieds : contract_id:bigint(20) unsigned serie_id:bigint(20) unsigned number:int(11) amount:decimal(8,2) description:varchar(120) 
reference_1:text reference_2:text reference_3:text reference_4:text reference_5:text sending_signature:tinyint(1) pay:date payment:date 
request_code_1:varchar(120) date_code_1:date request_code_2:varchar(120) date_code_2:date note:varchar(120) confirming_id:bigint(20) unsigned 
method_id:bigint(20) unsigned manager_id:bigint(20) unsigned date_7:date date_3:date organism_id:bigint(20) unsigned technical_id:bigint(20) unsigned 
block_1:tinyint(1) block_2:tinyint(1)

[supplys] Supply *** Supplys : concept:varchar(120) amount:decimal(10,2) units:decimal(10,2) supply_id:bigint(20) unsigned supply_type:varchar(120)

[taks] Tak *** Taks : name:varchar(120) description:varchar(120) finalized:tinyint(1) task_id:bigint(20) unsigned task_type:varchar(120)

[temp_absences] TempAbsence *** TempAbsences : time_id:bigint(20) unsigned type:varchar(255) start_at:datetime end_at:datetime active:tinyint(1)

[ticket_issue_works] TicketIssueWork *** TicketIssueWorks : ticket_issues_id:bigint(20) unsigned technical_id:bigint(20) unsigned work:text description:text 
time:varchar(120) type:varchar(120)

[ticket_issues] TicketIssue *** TicketIssues : created_by_id:bigint(20) unsigned employee_id:bigint(20) unsigned department_id:bigint(20) unsigned 
office_id:bigint(20) unsigned subject:varchar(120) message:varchar(120) phone:varchar(120) type:varchar(120) technical_id:bigint(20) unsigned end:timestamp 
solution:varchar(120) rating_value:int(11) rating_description:varchar(120) production_unit_id:bigint(20) unsigned

[tickets] Ticket *** Tickets : number:int(11) ticket_date:date manager_id:bigint(20) unsigned vendor_id:bigint(20) unsigned method_id:bigint(20) unsigned 
concept:text amount:decimal(10,2) conciliation:varchar(120) note:varchar(120) block_1:tinyint(1) group_id:bigint(20) unsigned imputation_id:bigint(20) unsigned 
imputation_type:varchar(120) date_accounting:date company_id:bigint(20) unsigned

[tickets_imputations] TicketsImputation *** TicketsImputations : method_id:bigint(20) unsigned imputation_id:bigint(20) unsigned imputation_type:varchar(120) 
exclude_groups:longtext

[times] Time *** Times : employee_id:bigint(20) unsigned date:date start_at:datetime end_at:datetime work_home:tinyint(1) summer_day:tinyint(1) 
start_device:text end_device:text

[total_cost_classifications] TotalCostClassification *** TotalCostClassifications : date:date classification_id:bigint(20) unsigned company_id:bigint(20) 
unsigned type:varchar(120) cost:decimal(20,10)

[tracings] Tracing *** Tracings : client_id:bigint(20) unsigned type:varchar(120) contact:date comments:varchar(850) employee_id:bigint(20) unsigned 
link:varchar(999) manager_id:bigint(20) unsigned next_contact:date

[trackings] Tracking *** Trackings : title:varchar(120) description:varchar(999) tracking_id:bigint(20) unsigned tracking_type:varchar(120) status:varchar(120) 
link:varchar(999)

[trainings] Training *** Trainings : type_id:bigint(20) unsigned name:varchar(250) bonus:tinyint(1) practice:tinyint(1) duration:int(11) url:varchar(120) 
obligatory:tinyint(1) description:varchar(500) online:tinyint(1) formation:varchar(120) date:date time:varchar(120) company:varchar(120) address:varchar(120) 
renew:tinyint(1) periodicity:varchar(120) renew_date:date done:tinyint(1) date_end:date date_certification:date caducity:date

[triennia] Triennia *** Triennias : value:bigint(20) percentage:bigint(20)

[trip_assignments] TripAssignment *** TripAssignments : frequent_travel:varchar(120) origin:varchar(120) destiny:varchar(120) departure_date:date 
departure_time:datetime return_date:date return_time:datetime registration:varchar(120) brand:varchar(120) model:varchar(120) travel_mode:varchar(120) 
observations:varchar(999) request_id:bigint(20) unsigned booking:varchar(120) provider:varchar(120) amount:decimal(8,2) incidents:varchar(999) 
cancellation:tinyint(1) denied:date approved:date

[types] Type *** Types : name:varchar(120) description:varchar(800)

[types_cycles] TypesCycle *** TypesCycles : name:varchar(120) description:varchar(120) since:decimal(10,2) until:decimal(10,2) cash:tinyint(1) 
transfer:tinyint(1) domiciliation:tinyint(1) administration:tinyint(1) boss:tinyint(1) boss_department:tinyint(1) director:tinyint(1) manager:tinyint(1) 
enabled:tinyint(1) company_id:bigint(20) unsigned

[types_epis] TypesEpi *** TypesEpis : name:varchar(250) description:varchar(500) frame_unit_price:decimal(8,2)

[types_margins] TypesMargin *** TypesMargins : name:varchar(120) description:varchar(120) since:decimal(8,2) until:decimal(8,2) administration:tinyint(1) 
boss:tinyint(1) boss_department:tinyint(1) director:tinyint(1) manager:tinyint(1)

[types_trainings] TypesTraining *** TypesTrainings : name:varchar(120) description:varchar(999)

[uniflows] Uniflow *** Uniflows : employee_id:bigint(20) unsigned code:varchar(120) observations:text

[user_capability_scope_audits] UserCapabilityScopeAudit *** UserCapabilityScopeAudits : target_user_id:bigint(20) unsigned permission_id:bigint(20) unsigned 
permission_name:varchar(120) permission_guard:varchar(32) operation:enum('set_scope','revoke_company','revoke_scope') before_state:longtext after_state:longtext
result:enum('applied','rejected','failed') execution_context:varchar(120)

[user_capability_scope_companies] UserCapabilityScopeCompany *** UserCapabilityScopeCompanies : user_capability_scope_id:bigint(20) unsigned 
company_id:bigint(20) unsigned unit_mode:enum('ALL','SELECTED')

[user_capability_scope_units] UserCapabilityScopeUnit *** UserCapabilityScopeUnits : user_capability_scope_company_id:bigint(20) unsigned 
production_unit_id:bigint(20) unsigned

[user_capability_scopes] UserCapabilityScope *** UserCapabilityScopes : user_id:bigint(20) unsigned permission_id:bigint(20) unsigned

[users] User *** Users : name:varchar(255) email:varchar(255) email_verified_at:timestamp password:varchar(255) remember_token:varchar(100) active:tinyint(1) 
timezone:varchar(120)

[vendor_bill_bulk_imputation_run_items] VendorBillBulkImputationRunItem *** VendorBillBulkImputationRunItems : run_id:bigint(20) unsigned bill_id:bigint(20) 
unsigned number_invoice:varchar(120) company_id:bigint(20) unsigned date_imputation:date previous_imputations:longtext new_imputations:longtext

[vendor_bill_bulk_imputation_runs] VendorBillBulkImputationRun *** VendorBillBulkImputationRuns : fingerprint:char(64) active_fingerprint:char(64) 
user_id:bigint(20) unsigned vendor_id:bigint(20) unsigned company_id:bigint(20) unsigned billing_year:smallint(5) unsigned original_file_name:varchar(120) 
file_sha256:char(64) status:varchar(24) invoices_count:int(10) unsigned lines_count:int(10) unsigned deleted_count:int(10) unsigned created_count:int(10) 
unsigned warnings:longtext verification:longtext failure_reason:text started_at:timestamp completed_at:timestamp

[vendor_company_department] VendorCompanyDepartment *** VendorCompanyDepartments : vendor_id:bigint(20) unsigned department_id:bigint(20) unsigned

[vendor_production_units] VendorProductionUnit *** VendorProductionUnits : vendor_id:bigint(20) unsigned production_unit_id:bigint(20) unsigned

[vendors] Vendor *** Vendors : name:text nif:text nif_hash:varchar(64) description:text mail:text tax_residence:text phone:text phone_hash:varchar(64) 
locked:tinyint(1) type_imputation:varchar(120) number_account:text ledger_account:varchar(120) postal_code:text population:text province:text web:text 
contact:text commercial:text commercial_hash:varchar(64) employee_id:bigint(20) unsigned activity:text type:varchar(120) classification:varchar(120) 
place_work:text description_work:text name_fiscal:text address:text send_request:varchar(120) request_documents:varchar(120) completed_vendor:text 
code:varchar(120) category_id:bigint(20) unsigned active:tinyint(1) is_ticket:tinyint(1)

[vendors_company] VendorsCompany *** VendorsCompanies : name:varchar(120) nif:varchar(120) email:varchar(120) phone:varchar(120) address:text 
description:varchar(120) postal_code:varchar(120) population:varchar(120) province:varchar(120) web:varchar(120) contact:varchar(120) active:tinyint(1) 
commercial:varchar(800)

[work_histories] WorkHistory *** WorkHistories : start:date end:date job_type:varchar(120) days_work_home:int(11) employee_id:bigint(20) unsigned 
observations:varchar(800)

[work_periods] WorkPeriod *** WorkPeriods : employee_id:bigint(20) unsigned start:date end:date observations:varchar(999)

[workdays] Workday *** Workdays : name:varchar(200) active:tinyint(1) working:tinyint(1) start_since:time start_until:time end_since:time end_until:time 
type:varchar(100) description:varchar(300) color:varchar(255)

[year_holidays] YearHoliday *** YearHolidays : year:int(11) value:int(11) office_id:bigint(20) unsigned

[zones] Zone *** Zones : name:varchar(120) department_id:bigint(20) unsigned production_unit_id:bigint(20) unsigned



